# Miniature camera lens, 5 elements, 3.864 mm

- lens: US9575290B2/example-3
- source: US9575290B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.864
- f_number: 2.43
- half_field_deg: 38.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
3.864 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.26288 | 0.548 | 1.54488 / 54.87 | element 1, asphere |
| 2 | 13.20388 | 0.02 | air | asphere |
| 3 | infinity | 0.059 | air | stop |
| 4 | -5.47913 | 0.238 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 6.54576 | 0.254 | air | asphere |
| 6 | 2.84194 | 0.254 | 1.63351 / 23.63 | element 3, asphere |
| 7 | 3.50056 | 0.529 | air | asphere |
| 8 | -5.83669 | 0.452 | 1.63351 / 23.63 | element 4, asphere |
| 9 | -11.14438 | 0.269 | air | asphere |
| 10 | 1.5159 | 0.556 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 1.15185 | 0.523 | air | asphere |
| 12 | infinity | 0.25 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.288 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.2702193 | -8.0664666E-03 | 3.9029948E-02 | -6.055577E-01 | 9.9017623E+00 | -4.3818227E+01 | 5.6047973E+01 | 1.2623525E+02 |
| 2 | 3.7299332 | -2.0748427E-03 | -3.0193222E-01 | 1.499656E+00 | -4.9629697E-01 | -2.8513402E+01 | 1.0796327E+02 | -1.2875333E+02 |
| 4 | -11.959541 | -5.2568148E-03 | -6.1124314E-03 | -2.3875783E+00 | 2.0924135E+01 | -7.8913381E+01 | 1.307221E+02 | 3.4946046E+01 |
| 5 | 14.305363 | -2.1050737E-02 | 6.5137211E-01 | -9.3212881E+00 | 6.0312951E+01 | -1.9520808E+02 | 2.1365186E+02 | 5.6106344E+02 |
| 6 | -9.0795172 | -1.0712694E-02 | -1.9901348E-01 | -3.1068543E-01 | -5.7133767E+00 | 7.538849E+01 | -3.8441669E+02 | 9.6831284E+02 |
| 7 | 5.866804 | -1.9245571E-03 | -1.9759656E-01 | -8.5890189E-01 | 4.801398E+00 | -1.3025802E+01 | 1.9701445E+01 | -2.095124E+01 |
| 8 | -17.537596 | 8.1344303E-03 | 2.1755664E-01 | -1.7719184E-01 | -5.1481218E+00 | 2.0496788E+01 | -3.3014237E+01 | 2.0230119E+01 |
| 9 | -14.152043 | 2.2317963E-02 | -7.3095724E-01 | 2.6796142E+00 | -7.6188608E+00 | 1.5897503E+01 | -2.0040299E+01 | 1.0751588E+01 |
| 10 | -10.0759936 | -9.3304439E-04 | -3.8857748E-01 | 2.6073899E-02 | 5.3393146E-01 | -3.9850954E-01 | -6.571456E-02 | 1.2796644E-01 |
| 11 | -5.5317892 | -1.0836589E-03 | -1.9905927E-01 | -9.9694356E-03 | 2.6433807E-01 | -1.8299641E-01 | -2.3302742E-02 | 6.1536874E-02 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | -4.5048008E+02 | 2.5703326E+02 | 7.2294581E+02 | -1.352301E+03 | 8.3599727E+02 | -1.1624008E+02 | -4.4907797E+01 |
| 2 | -2.3198738E+01 | 9.383746E+01 | -8.3015805E+01 | 7.8355706E+02 | -1.8628321E+03 | 1.6776135E+03 | -5.3839816E+02 |
| 4 | -4.2741936E+02 | 3.7985605E+02 | 2.8326135E+02 | -1.8047306E+02 | -9.9504875E+02 | 1.3201389E+03 | -4.8662025E+02 |
| 5 | -1.9269144E+03 | 6.497602E+02 | 5.8588415E+03 | -1.2252424E+04 | 1.0937007E+04 | -4.5991147E+03 | 6.9992993E+02 |
| 6 | -8.9291594E+02 | -1.4413697E+03 | 5.3286083E+03 | -6.9367262E+03 | 4.6035893E+03 | -1.4611546E+03 | 1.4625479E+02 |
| 7 | 2.150393E+01 | -9.659116E+00 | -1.8288416E+01 | 1.9379455E+01 | 1.1421768E+01 | -2.0552851E+01 | 6.5902431E+00 |
| 8 | 5.9219024E+00 | -1.4413792E+01 | 9.0908253E+00 | -6.9263953E+00 | 4.7173804E+00 | -9.3710285E-01 | -1.8574254E-01 |
| 9 | 5.5934361E+00 | -1.2699723E+01 | 7.8527547E+00 | -1.5654722E+00 | -4.4086111E-01 | 2.4594967E-01 | -2.8675493E-02 |
| 10 | 2.7290586E-02 | -3.4030956E-02 | -4.4227799E-03 | -3.6310351E-03 | 7.8404748E-03 | -1.1197463E-03 | -7.097591E-04 |
| 11 | -1.0054012E-02 | -5.5515526E-03 | -1.0271455E-03 | 1.822256E-03 | -5.0066402E-04 | 4.0414578E-04 | -2.5932683E-04 |

| surface | A17 | A18 | A19 |
|---|---|---|---|
| 1 | 0 | 0 | 0 |
| 2 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 |
| 5 | 0 | 0 | 0 |
| 6 | 0 | 0 | 0 |
| 7 | 0 | 0 | 0 |
| 8 | 0 | 0 | 0 |
| 9 | 0 | 0 | 0 |
| 10 | -7.1133388E-05 | 1.529476E-04 | -2.59733E-05 |
| 11 | 3.0435411E-05 | 1.77606E-05 | -4.0818E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.864 | mm | 0.0155 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.976 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
