# Miniature camera lens, 7 elements, 12.9 mm, f/1.6

- lens: US12461431B2/example-1100
- source: US12461431B2
- example: Example 1100, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.9
- f_number: 1.6
- half_field_deg: 16.97
- wavelength_um: 0.555
- reading: AI

## Description

A miniature camera lens by Corephotonics from a patent on pop-out lenses for telephones. It has 7
elements and 14 aspheric surfaces. The focal length is 12.9 mm at f/1.6, with a half field of 16.97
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
- Half field: 16.97 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.901 | air |  |
| 2 | 4.397 | 2.611 | 1.53 / 55.7 | element 1, asphere |
| 3 | 17.965 | 0.031 | air | asphere |
| 4 | 8.898 | 0.414 | 1.61 / 25.6 | element 2, asphere |
| 5 | 4.436 | 0.059 | air | asphere |
| 6 | 3.667 | 1.823 | 1.53 / 55.7 | element 3, asphere |
| 7 | 3.636 | 0.638 | air | asphere |
| 8 | 5.827 | 0.306 | 1.61 / 25.6 | element 4, asphere |
| 9 | 23.196 | 0.064 | air | asphere |
| 10 | -5.24 | 0.248 | 1.67 / 19.2 | element 5, asphere |
| 11 | -14.953 | 1.083 | air | asphere |
| 12 | -4.568 | 0.575 | 1.67 / 19.2 | element 6, asphere |
| 13 | -4.813 | 0.031 | air | asphere |
| 14 | 2.853 | 0.33 | 1.57 / 37.4 | element 7, asphere |
| 15 | 2.703 | 3.849 | air | asphere |
| 16 | infinity | 0.21 | 1.52 / 64.2 | filter |
| 17 | infinity | 0.35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.667368391107E-03 | 7.783785396292E-04 | -5.223224891313E-04 | 2.471934894353E-04 | -7.922946247592E-05 | 1.751279971371E-05 | -2.748082220479E-06 | 3.114557313357E-07 | -2.56115757786E-08 | 1.514562785453E-09 | -6.276660167342E-11 | 1.729012054806E-12 | -2.839735334603E-14 | 2.100301580623E-16 |
| 3 | 0 | -1.313690442409E-03 | 4.122500018457E-03 | -2.457220656833E-03 | 6.969753862925E-04 | -1.217033429392E-04 | 1.426282387052E-05 | -1.154064938748E-06 | 6.411425001474E-08 | -2.362653665819E-09 | 5.419937038456E-11 | -7.502640112773E-13 | 1.067776103204E-14 | -2.679736523472E-16 | 3.393113004967E-18 |
| 4 | 0 | 3.205614671859E-02 | -1.161232351603E-02 | 2.303365854821E-03 | -4.508197782979E-04 | 9.64989392195E-05 | -1.67250274898E-05 | 2.047194732248E-06 | -1.769424967789E-07 | 1.11189719575E-08 | -5.185246504037E-10 | 1.780330916399E-11 | -4.269461722905E-13 | 6.333574538132E-15 | -4.320993358578E-17 |
| 5 | 0 | 9.138698609194E-02 | -3.365336321946E-02 | 4.570106440507E-04 | 5.858659570355E-03 | -3.909147416113E-03 | 1.616654617246E-03 | -4.781033490034E-04 | 1.036528773372E-04 | -1.64599554263E-05 | 1.887299400034E-06 | -1.516900789228E-07 | 8.090742308263E-09 | -2.568043857282E-10 | 3.667155614156E-12 |
| 6 | 0 | 6.006595405667E-02 | -2.570312993191E-02 | 5.123473981591E-03 | -4.866645137017E-04 | 4.835056550165E-06 | 2.935672978158E-06 | -1.79469317034E-07 | -7.873590889925E-09 | 1.499268356183E-09 | -8.581484393845E-11 | 2.670124965587E-12 | -4.851264426307E-14 | 4.862218967226E-16 | -2.088979341806E-18 |
| 7 | 0 | -3.331448773163E-02 | 1.859176469575E-02 | -1.217184529219E-02 | 4.725084704105E-03 | -9.298937694438E-04 | -3.347502445444E-05 | 8.025281300139E-05 | -2.633993515857E-05 | 5.021400085068E-06 | -6.341411943244E-07 | 5.408366772433E-08 | -3.015114881279E-09 | 9.959261423759E-11 | -1.479896078697E-12 |
| 8 | 0 | -5.966065807477E-02 | 1.363004192527E-02 | 2.988084553219E-03 | -2.347972229087E-03 | 5.775387193589E-04 | -9.744591836731E-05 | 1.830755065905E-05 | -3.428365307949E-06 | 4.585253951865E-07 | -3.938867619536E-08 | 2.121460441864E-09 | -6.910998534961E-11 | 1.239285159776E-12 | -9.325728069293E-15 |
| 9 | 0 | -2.959048337541E-01 | 1.637562829828E+00 | -3.843956394654E+00 | 5.218858600249E+00 | -4.611448596879E+00 | 2.803795677429E+00 | -1.198997631295E+00 | 3.596746682091E-01 | -7.333604470063E-02 | 9.266974495151E-03 | -5.026038131451E-04 | -3.358378044561E-05 | 6.830148363049E-06 | -3.12281157284E-07 |
| 10 | 0 | -1.048529568484E-01 | 1.423234401207E+00 | -3.588902632425E+00 | 4.88802950948E+00 | -4.220983225179E+00 | 2.444656362161E+00 | -9.570346280959E-01 | 2.420785621149E-01 | -3.231090125851E-02 | -9.010216046693E-04 | 1.244526978333E-03 | -2.3149527301E-04 | 2.012961675366E-05 | -7.141230583294E-07 |
| 11 | 0 | 5.836889531142E-02 | 2.576560536803E-01 | -8.8518776616E-01 | 1.415039429532E+00 | -1.41409562721E+00 | 9.624111070661E-01 | -4.617113716486E-01 | 1.579477029014E-01 | -3.836665808082E-02 | 6.487798434188E-03 | -7.331480552601E-04 | 5.121944468777E-05 | -1.881725276127E-06 | 2.324555106494E-08 |
| 12 | 0 | 4.86867568534E-02 | -5.862417868418E-02 | 4.974063614001E-02 | -2.78030231483E-02 | 1.016472444014E-02 | -2.487176262131E-03 | 4.099638259493E-04 | -4.56984289962E-05 | 3.435557372736E-06 | -1.714096663778E-07 | 5.454048761726E-09 | -1.013980640177E-10 | 8.872203738231E-13 | -1.380568599768E-15 |
| 13 | 0 | -6.321872081442E-02 | 1.053494977545E-01 | -1.470114702502E-01 | 1.66276884563E-01 | -1.347059187222E-01 | 7.636707967151E-02 | -3.066251506924E-02 | 8.792431514276E-03 | -1.792750518638E-03 | 2.545706533907E-04 | -2.408065168573E-05 | 1.38986434043E-06 | -4.024977624705E-08 | 2.994261240834E-10 |
| 14 | 0 | -2.4244621079E-01 | 1.41760575443E-01 | -4.411905800988E-02 | -7.472913726413E-03 | 1.449895128975E-02 | -7.45644980525E-03 | 2.304560710837E-03 | -4.805311898934E-04 | 6.923076633466E-05 | -6.793164024301E-06 | 4.341985464487E-07 | -1.654561471606E-08 | 3.090053944443E-10 | -1.433162518317E-12 |
| 15 | 0 | -1.462175751396E-01 | 2.890579879779E-02 | 4.291395245582E-02 | -5.913334647332E-02 | 3.941920114639E-02 | -1.717855970458E-02 | 5.290086163275E-03 | -1.184419009362E-03 | 1.940150439275E-04 | -2.303347598744E-05 | 1.93062042351E-06 | -1.084555089129E-07 | 3.670764851252E-09 | -5.670063048225E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.9 | mm | 0.85 | printed | lens table of Example 1100 in text.md |
| f_e1 | focal length of element 1 |  | 10.166 | mm | 0.508 | printed | lens table of Example 1100 in text.md |
| f_e2 | focal length of element 2 |  | -14.827 | mm | 0.741 | printed | lens table of Example 1100 in text.md |
| f_e3 | focal length of element 3 |  | 41.032 | mm | 2.105 | printed | lens table of Example 1100 in text.md |
| f_e4 | focal length of element 4 |  | 12.497 | mm | 0.625 | printed | lens table of Example 1100 in text.md |
| f_e5 | focal length of element 5 |  | -12.04 | mm | 0.602 | printed | lens table of Example 1100 in text.md |
| f_e6 | focal length of element 6 |  | -2656.172 | mm | 8819.062 | printed | lens table of Example 1100 in text.md |
| f_e7 | focal length of element 7 |  | -447.224 | mm | 250.012 | printed | lens table of Example 1100 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the aspheric faces as Forbes Q-con terms A0, A1, ... with a norm radius. They are
  converted to powers of r here; that is exact.
- The indices are printed with two decimals, at 555 nm; so the focal length can differ by a percent.
- The lens is given in the state for taking pictures. For storage the space behind the last lens
  collapses.
- **Focal length:** printed 12.9 mm. The table gives 13.67 mm, and 13.41 mm with finer indices taken
  from the printed focal lengths of the single lenses, which all fit. The total length 12.62 mm fits
  too. The reason was not found.
- The table was read by an AI from the text of the patent and traced before it was taken.
