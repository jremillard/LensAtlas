# Miniature camera lens, 5 elements, 4.44 mm

- lens: US9201218B2/example-7
- source: US9201218B2
- example: Example 7, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.44
- f_number: 2.97
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
4.44 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.17 | air | stop |
| 2 | 1.4348 | 0.42 | 1.53391 / 55.89 | element 1, asphere |
| 3 | 6.7356 | 0.24 | air | asphere |
| 4 | -21.8698 | 0.35 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 51.4993 | 0.32 | air | asphere |
| 6 | -3.6863 | 0.65 | 1.53391 / 55.89 | element 3, asphere |
| 7 | -5.7869 | 0.39 | air | asphere |
| 8 | 7.28 | 0.39 | 1.63351 / 23.63 | element 4, asphere |
| 9 | 5.2358 | 0.17 | air | asphere |
| 10 | 3.3729 | 1.04 | 1.53391 / 55.89 | element 5, asphere |
| 11 | 2.1668 | 0.49 | air | asphere |
| 12 | infinity | 0.14 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.44 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -21.052202 | -3.2934704E-02 | 1.2549619E+00 | -2.2727448E+00 | 3.6170653E+00 | -1.3417695E+01 | 3.473026E+01 | -1.9836952E+01 |
| 3 | -47.86467 | -8.3793525E-03 | 3.8863133E-02 | 6.0319489E-02 | -2.742535E+00 | 1.4323307E+01 | -3.4470975E+01 | 3.5750888E+01 |
| 4 | -10.8056815 | 1.2244657E-02 | -1.4299773E-01 | 6.4492137E-01 | -1.2430345E+00 | -1.7379588E+00 | 1.5378832E+01 | -3.7055446E+01 |
| 5 | -85.718445 | 2.293785E-02 | -3.2462395E-01 | 3.0119342E+00 | -1.6137402E+01 | 5.4335013E+01 | -1.1838166E+02 | 1.8547671E+02 |
| 6 | -25.078735 | -6.2332977E-02 | 1.4078473E-02 | 4.8258299E-01 | -3.6966533E+00 | 1.850854E+00 | 3.0226028E+01 | -8.7365699E+01 |
| 7 | -9.0768341 | 4.5409696E-02 | -3.6068152E-01 | 7.6109286E-01 | -1.1008364E+00 | 9.5193405E-02 | 1.1846134E+00 | -2.1703192E-01 |
| 8 | -11.047466 | 4.8254831E-02 | 1.3157022E-01 | -1.828691E+00 | 8.241037E+00 | -2.0821351E+01 | 3.0436659E+01 | -2.5586515E+01 |
| 9 | 0.7200149 | 5.4469228E-02 | 6.8687904E-03 | -4.3219695E-01 | 8.7118689E-01 | -1.1092652E+00 | 7.7200166E-01 | -1.1021412E-01 |
| 10 | -8.3461556 | 8.3715516E-02 | -3.7946258E-01 | 2.0166795E-01 | -3.8217258E-01 | 9.8103788E-01 | -1.1102309E+00 | 6.0748464E-01 |
| 11 | -6.8906219 | 2.1061834E-01 | -1.0671028E+00 | 2.3349321E+00 | -3.3702934E+00 | 3.1230063E+00 | -1.7317032E+00 | 4.3210171E-01 |

| surface | A10 | A11 | A12 | A13 | A14 |
|---|---|---|---|---|---|
| 2 | -1.2237553E+02 | 3.6565522E+02 | -4.7669718E+02 | 3.1481205E+02 | -8.5630502E+01 |
| 3 | 1.3563711E+00 | -2.5673688E+01 | -8.0180188E+00 | 3.7193524E+01 | -1.8163076E+01 |
| 4 | 4.3990984E+01 | -1.8470204E+01 | -1.5977052E+01 | 2.2837857E+01 | -8.2302422E+00 |
| 5 | -2.564377E+02 | 3.4822177E+02 | -3.7388534E+02 | 2.3925331E+02 | -6.5034193E+01 |
| 6 | 8.3200984E+01 | 3.0718772E+01 | -1.3087509E+02 | 1.0352078E+02 | -2.8112521E+01 |
| 7 | -1.4765007E+00 | 1.0155791E+00 | 2.6852802E-01 | -4.1170946E-01 | 9.2562267E-02 |
| 8 | 1.0049191E+01 | 1.4186553E+00 | -3.3125487E+00 | 1.3406425E+00 | -1.8985261E-01 |
| 9 | -2.6190422E-01 | 2.224687E-01 | -7.7848923E-03 | 1.1864688E-02 | -5.0348182E-04 |
| 10 | -1.0720031E-01 | -5.3528397E-02 | 3.4457739E-02 | -7.461729E-03 | 5.9266123E-04 |
| 11 | 9.0077094E-02 | -1.0794651E-01 | 3.6216676E-02 | -5.7946162E-03 | 3.7424645E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.44 | mm | 0.0178 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.02 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
- Edge of the field: with the printed numbers no ray through the center of the stop gets there.
  Rays that enter at more than 23.0 degrees are totally reflected at surface 9. A12 of surface 9
  (-7.7848923E-03) is probably ten times too small: with -7.7848923E-02 the light gets through to
  the edge and the image is sharp. The numbers were compared with the text and stay as printed.
