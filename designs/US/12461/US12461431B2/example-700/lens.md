# Miniature camera lens, 7 elements, 12.64 mm, f/1.86

- lens: US12461431B2/example-700
- source: US12461431B2
- example: Example 700, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.64
- f_number: 1.86
- half_field_deg: 23.5
- wavelength_um: 0.555
- reading: AI

## Description

A miniature camera lens by Corephotonics from a patent on pop-out lenses for telephones. It has 7
elements and 14 aspheric surfaces. The focal length is 12.64 mm at f/1.86, with a half field of 23.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 555 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 5.134 | 1.306 | 1.53 / 55.7 | element 1, asphere |
| 3 | 10.372 | 0.057 | air | asphere |
| 4 | 4.946 | 1.731 | 1.53 / 55.7 | element 2, asphere |
| 5 | 30.023 | 0.099 | air | asphere |
| 6 | 12.71 | 0.429 | 1.66 / 20.4 | element 3, asphere |
| 7 | 4.16 | 1.218 | air | asphere |
| 8 | 29.157 | 0.526 | 1.57 / 37.4 | element 4, asphere |
| 9 | -13.535 | 0.649 | air | asphere |
| 10 | -2.911 | 0.804 | 1.67 / 19.2 | element 5, asphere |
| 11 | -3.605 | 0.279 | air | asphere |
| 12 | 12.82 | 0.594 | 1.67 / 19.2 | element 6, asphere |
| 13 | -8.949 | 0.035 | air | asphere |
| 14 | -35.405 | 0.386 | 1.59 / 28.4 | element 7, asphere |
| 15 | 3.992 | 4.366 | air | asphere |
| 16 | infinity | 0.21 | 1.52 / 64.2 | filter |
| 17 | infinity | 0.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 3.266987817958E-03 | -3.129715971343E-03 | 2.267536979652E-03 | -1.456090608794E-03 | 7.011691416917E-04 | -2.422799823933E-04 | 5.971335559046E-05 | -1.0551301048E-05 | 1.338167054208E-06 | -1.207170587678E-07 | 7.556503731099E-09 | -3.11796331245E-10 | 7.620184524792E-12 | -8.347079600185E-14 |
| 3 | 0 | 9.558307587358E-02 | -1.060695394469E-01 | 6.552781417679E-02 | -2.812191843517E-02 | 8.734869738758E-03 | -1.998975219139E-03 | 3.402509017628E-04 | -4.317802317011E-05 | 4.062330828832E-06 | -2.789511153417E-07 | 1.356214803966E-08 | -4.415469932396E-10 | 8.621599136084E-12 | -7.62152198741E-14 |
| 4 | 0 | 9.501645766982E-02 | -1.02768105479E-01 | 6.227458114207E-02 | -2.625132723822E-02 | 7.939862795979E-03 | -1.750843444846E-03 | 2.845706028649E-04 | -3.423777467531E-05 | 3.037709366965E-06 | -1.959477847884E-07 | 8.923937658659E-09 | -2.715750470558E-10 | 4.947979482862E-12 | -4.075287460446E-14 |
| 5 | 0 | 2.802290286117E-02 | -3.794276057502E-02 | 2.899853916343E-02 | -1.53901622639E-02 | 5.732066127293E-03 | -1.524065919997E-03 | 2.935954149378E-04 | -4.128256165782E-05 | 4.230078398828E-06 | -3.118941411238E-07 | 1.609042879586E-08 | -5.503172504905E-10 | 1.11910510859E-11 | -1.022636161389E-13 |
| 6 | 0 | 1.1844628833E-02 | -3.052527867766E-02 | 3.299401552473E-02 | -2.002586984329E-02 | 7.872209056552E-03 | -2.125054787999E-03 | 4.032733285054E-04 | -5.399671644304E-05 | 5.032055138284E-06 | -3.147658316239E-07 | 1.220249723761E-08 | -2.366130813339E-10 | 1.991667854386E-13 | 4.952557767719E-14 |
| 7 | 0 | -1.497102573264E-02 | 1.41490418275E-02 | -1.565527734164E-02 | 2.096194396213E-02 | -1.855585966368E-02 | 1.058344655722E-02 | -4.076140996754E-03 | 1.091958112454E-03 | -2.057056291544E-04 | 2.710968986274E-05 | -2.442731200682E-06 | 1.43162321833E-07 | -4.911537386817E-09 | 7.477465607157E-11 |
| 8 | 0 | -1.877157525867E-02 | 6.234374341571E-03 | -1.439559096186E-03 | 3.938059437348E-04 | -1.306336546143E-04 | -3.908311351635E-05 | 6.994165022394E-05 | -3.210897873417E-05 | 7.878423122305E-06 | -1.176308081389E-06 | 1.096863911521E-07 | -6.194505803529E-09 | 1.915218637711E-10 | -2.439350865351E-12 |
| 9 | 0 | -8.243181462683E-03 | -5.006572789559E-04 | 1.606249159283E-02 | -2.071957066699E-02 | 1.602355531362E-02 | -8.567962349516E-03 | 3.245968468099E-03 | -8.707737301647E-04 | 1.642793727268E-04 | -2.146116087803E-05 | 1.882881231143E-06 | -1.047297619105E-07 | 3.290290303517E-09 | -4.353897454361E-11 |
| 10 | 0 | 4.26163569167E-02 | -1.064504982673E-02 | 2.73070786154E-02 | -3.680433756451E-02 | 2.956689534251E-02 | -1.60934534658E-02 | 6.21491425662E-03 | -1.729210499191E-03 | 3.468811442055E-04 | -4.959715904647E-05 | 4.920105468834E-06 | -3.212199937533E-07 | 1.239171626887E-08 | -2.136753918268E-10 |
| 11 | 0 | 2.809351374446E-02 | -2.140030345776E-02 | 4.369207610375E-02 | -4.545648692535E-02 | 2.917437950074E-02 | -1.281760159121E-02 | 4.014747943237E-03 | -9.069412366183E-04 | 1.468655800758E-04 | -1.667366264324E-05 | 1.269937083707E-06 | -5.968358072058E-08 | 1.448569667389E-09 | -1.064034451621E-11 |
| 12 | 0 | -5.067109099772E-03 | -3.381551626875E-02 | 3.430976761358E-02 | -7.170032358798E-03 | -1.304046142538E-02 | 1.392890930052E-02 | -7.154267233595E-03 | 2.320860674926E-03 | -5.095704526453E-04 | 7.698480350653E-05 | -7.898774773609E-06 | 5.261840665271E-07 | -2.053451908753E-08 | 3.563475440012E-10 |
| 13 | 0 | 1.727765610271E-01 | -4.243512857302E-01 | 5.048061062997E-01 | -3.721588637623E-01 | 1.836823847448E-01 | -6.299657236329E-02 | 1.527007585825E-02 | -2.623192297668E-03 | 3.157869001884E-04 | -2.584516054086E-05 | 1.347798285188E-06 | -3.840814119792E-08 | 3.166589279369E-10 | 6.307265910593E-12 |
| 14 | 0 | 1.5960728768E-01 | -4.536247028159E-01 | 5.554852303074E-01 | -4.194789124735E-01 | 2.131107186326E-01 | -7.584544721279E-02 | 1.931388094803E-02 | -3.55180798067E-03 | 4.713973326347E-04 | -4.46314504531E-05 | 2.93476368757E-06 | -1.271678185883E-07 | 3.261516357762E-09 | -3.747155060223E-11 |
| 15 | 0 | -5.181309786805E-02 | 6.272753815515E-03 | 6.359239730616E-03 | -6.272406506012E-03 | 3.06889065545E-03 | -9.843545163113E-04 | 2.212520835315E-04 | -3.569646337963E-05 | 4.157159882375E-06 | -3.464839920146E-07 | 2.015298989158E-08 | -7.768971893916E-10 | 1.784138202281E-11 | -1.848613697815E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.64 | mm | 0.4 | printed | lens table of Example 700 in text.md |
| f_e1 | focal length of element 1 |  | 17.433 | mm | 0.872 | printed | lens table of Example 700 in text.md |
| f_e2 | focal length of element 2 |  | 10.7776 | mm | 0.539 | printed | lens table of Example 700 in text.md |
| f_e3 | focal length of element 3 |  | -9.467 | mm | 0.473 | printed | lens table of Example 700 in text.md |
| f_e4 | focal length of element 4 |  | 16.293 | mm | 0.815 | printed | lens table of Example 700 in text.md |
| f_e5 | focal length of element 5 |  | -41.963 | mm | 2.201 | printed | lens table of Example 700 in text.md |
| f_e6 | focal length of element 6 |  | 7.872 | mm | 0.394 | printed | lens table of Example 700 in text.md |
| f_e7 | focal length of element 7 |  | -6.046 | mm | 0.302 | printed | lens table of Example 700 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the aspheric faces as Forbes Q-con terms A0, A1, ... with a norm radius. They are
  converted to powers of r here; that is exact.
- The indices are printed with two decimals, at 555 nm; so the focal length can differ by a percent.
- The lens is given in the state for taking pictures. For storage the space behind the last lens
  collapses.
- Table 1 prints a focal length of 12.70 mm, the lens table 12.64 mm. With finer indices, taken from
  the printed focal lengths of the single lenses, it is 12.71 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
