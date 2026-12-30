# Miniature camera lens, 7 elements, 12.36 mm, f/1.8

- lens: US12461431B2/example-800
- source: US12461431B2
- example: Example 800, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.36
- f_number: 1.8
- half_field_deg: 24
- wavelength_um: 0.555
- reading: AI

## Description

A miniature camera lens by Corephotonics from a patent on pop-out lenses for telephones. It has 7
elements and 14 aspheric surfaces. The focal length is 12.36 mm at f/1.8, with a half field of 24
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
- Half field: 24 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.595 | 0.399 | 1.67 / 19.2 | element 1, asphere |
| 2 | 5.665 | 0.036 | air | asphere |
| 3 | 4.272 | 2.966 | 1.53 / 55.7 | element 2, asphere |
| 4 | 9.488 | 0.311 | air | asphere |
| 5 | 7.176 | 0.504 | 1.66 / 20.4 | element 3, asphere |
| 6 | 3.563 | 0.131 | air | asphere |
| 7 | 3.43 | 0.714 | 1.57 / 37.4 | element 4, asphere |
| 8 | 10.207 | 1.08 | air | asphere |
| 9 | -2.634 | 0.318 | 1.66 / 20.4 | element 5, asphere |
| 10 | -3.125 | 0.401 | air | asphere |
| 11 | -55.421 | 0.774 | 1.67 / 19.2 | element 6, asphere |
| 12 | -5.864 | 0.035 | air | asphere |
| 13 | 12.688 | 0.461 | 1.59 / 28.4 | element 7, asphere |
| 14 | 3.406 | 4.105 | air | asphere |
| 15 | infinity | 0.21 | 1.52 / 64.2 | filter |
| 16 | infinity | 0.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 8.175769862305E-03 | -1.024260179181E-02 | 4.568652732901E-03 | -6.565642345807E-04 | -2.798237043115E-04 | 1.736639938108E-04 | -4.656794576868E-05 | 7.813634218782E-06 | -8.926566789464E-07 | 7.096968116109E-08 | -3.884362935297E-09 | 1.400383351362E-10 | -3.000487577972E-12 | 2.898862619769E-14 |
| 2 | 0 | 7.646569893365E-02 | -1.010044586057E-01 | 7.325374438907E-02 | -3.385750313116E-02 | 1.067102560784E-02 | -2.398194671031E-03 | 3.943566039305E-04 | -4.800175706227E-05 | 4.323050524295E-06 | -2.843784499434E-07 | 1.327465497717E-08 | -4.161735822015E-10 | 7.850037255181E-12 | -6.724872341832E-14 |
| 3 | 0 | 7.872661750574E-02 | -1.015781295882E-01 | 7.501944844363E-02 | -3.548274500174E-02 | 1.147120379602E-02 | -2.640512855565E-03 | 4.428904096716E-04 | -5.466248085755E-05 | 4.956331557183E-06 | -3.257032536146E-07 | 1.506574885973E-08 | -4.642719060918E-10 | 8.541003243935E-12 | -7.084365992286E-14 |
| 4 | 0 | 4.28372154118E-02 | -6.877310595292E-02 | 5.606626910993E-02 | -3.109296181639E-02 | 1.201745433503E-02 | -3.295289888425E-03 | 6.510470835028E-04 | -9.348382722892E-05 | 9.752223031433E-06 | -7.305486907227E-07 | 3.823764144095E-08 | -1.325579668675E-09 | 2.730513364824E-11 | -2.526187706782E-13 |
| 5 | 0 | 9.872854308644E-02 | -1.754801995025E-01 | 1.629698668153E-01 | -1.021175762767E-01 | 4.441053059864E-02 | -1.364952082045E-02 | 3.011393307673E-03 | -4.810935007948E-04 | 5.564063957432E-05 | -4.605902055171E-06 | 2.656608379216E-07 | -1.012737025676E-08 | 2.290920133683E-10 | -2.326339061534E-12 |
| 6 | 0 | 1.467869690876E-01 | -3.14615024118E-01 | 3.140833382395E-01 | -1.945717004633E-01 | 7.877176732059E-02 | -2.107763690931E-02 | 3.622429804411E-03 | -3.487440002331E-04 | 4.512995149862E-06 | 3.511743737747E-06 | -4.919842929949E-07 | 3.300937604152E-08 | -1.169456577791E-09 | 1.76535654184E-11 |
| 7 | 0 | 7.355771284566E-02 | -1.627694428653E-01 | 1.271657176984E-01 | -3.506945262011E-02 | -1.597738783978E-02 | 1.903977710584E-02 | -8.781694115678E-03 | 2.484352282977E-03 | -4.721636985208E-04 | 6.163131365491E-05 | -5.463977875173E-06 | 3.147857717063E-07 | -1.063490633418E-08 | 1.59903936324E-10 |
| 8 | 0 | -3.49406695421E-03 | 6.248688188534E-03 | -1.197987536452E-02 | 1.706201929017E-02 | -1.104324548222E-02 | 3.649433482113E-03 | -5.288500297719E-04 | -4.428553401324E-05 | 3.522876102624E-05 | -7.300075554352E-06 | 8.307436185264E-07 | -5.548285291822E-08 | 2.035264548161E-09 | -3.159366614319E-11 |
| 9 | 0 | 3.757360193963E-02 | 5.13467877079E-03 | -5.696950472239E-04 | -8.481975841413E-04 | 1.731772808404E-03 | -2.547948529924E-03 | 1.899001523116E-03 | -8.282399785916E-04 | 2.30170698035E-04 | -4.212464900011E-05 | 5.064248366531E-06 | -3.848544055987E-07 | 1.67525282337E-08 | -3.180428519965E-10 |
| 10 | 0 | 3.057579876356E-02 | -3.268566235265E-03 | 7.239823435692E-03 | -2.255745151282E-03 | -1.129595225136E-03 | 3.841642267069E-04 | 4.088326618481E-04 | -3.45137726492E-04 | 1.24290954359E-04 | -2.632136614032E-05 | 3.492146283399E-06 | -2.860413582396E-07 | 1.324557835533E-08 | -2.653970988526E-10 |
| 11 | 0 | 4.612478306013E-03 | -1.738088977065E-02 | 9.191412462395E-03 | 5.16561311366E-03 | -1.160507014706E-02 | 9.082421692908E-03 | -4.37183819832E-03 | 1.433191779087E-03 | -3.287736066773E-04 | 5.266904961717E-05 | -5.755905557471E-06 | 4.077507401563E-07 | -1.683573930407E-08 | 3.069904260345E-10 |
| 12 | 0 | 1.562880887462E-02 | -6.291388575793E-02 | 7.220788132308E-02 | -4.782419263987E-02 | 2.052001337189E-02 | -5.787370844059E-03 | 9.723486301861E-04 | -4.809341330306E-05 | -1.865592034381E-05 | 5.137386852591E-06 | -6.456721443067E-07 | 4.608655589288E-08 | -1.800382210851E-09 | 2.9998886614E-11 |
| 13 | 0 | -6.870376198571E-02 | -3.904393657714E-02 | 8.145026467945E-02 | -6.632849980002E-02 | 3.436149893047E-02 | -1.246452052371E-02 | 3.252116644447E-03 | -6.122157733313E-04 | 8.254720908808E-05 | -7.845610503118E-06 | 5.10626981858E-07 | -2.157585225077E-08 | 5.314475324057E-10 | -5.773677694834E-12 |
| 14 | 0 | -9.43983382503E-02 | 3.929997003789E-02 | -1.616289475427E-02 | 6.23946785098E-03 | -2.28876873505E-03 | 7.31174046134E-04 | -1.850714664633E-04 | 3.519638213771E-05 | -4.897801264802E-06 | 4.880824581338E-07 | -3.377184284623E-08 | 1.536219712187E-09 | -4.120066158754E-11 | 4.92432441918E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.36 | mm | 0.4 | printed | lens table of Example 800 in text.md |
| f_e1 | focal length of element 1 |  | 202.728 | mm | 51.373 | printed | lens table of Example 800 in text.md |
| f_e2 | focal length of element 2 |  | 12.084 | mm | 0.604 | printed | lens table of Example 800 in text.md |
| f_e3 | focal length of element 3 |  | -11.244 | mm | 0.562 | printed | lens table of Example 800 in text.md |
| f_e4 | focal length of element 4 |  | 8.73 | mm | 0.437 | printed | lens table of Example 800 in text.md |
| f_e5 | focal length of element 5 |  | -33.88 | mm | 1.694 | printed | lens table of Example 800 in text.md |
| f_e6 | focal length of element 6 |  | 9.627 | mm | 0.481 | printed | lens table of Example 800 in text.md |
| f_e7 | focal length of element 7 |  | -8.022 | mm | 0.401 | printed | lens table of Example 800 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the aspheric faces as Forbes Q-con terms A0, A1, ... with a norm radius. They are
  converted to powers of r here; that is exact.
- The indices are printed with two decimals, at 555 nm; so the focal length can differ by a percent.
- The lens is given in the state for taking pictures. For storage the space behind the last lens
  collapses.
- Table 1 prints a focal length of 12.00 mm, the lens table 12.36 mm. With finer indices, taken from
  the printed focal lengths of the single lenses, it is 12.03 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
