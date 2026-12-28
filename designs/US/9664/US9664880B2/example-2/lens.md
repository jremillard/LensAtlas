# Miniature camera lens, 5 elements, 4.139 mm, f/2.18

- lens: US9664880B2/example-2
- source: US9664880B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.139
- f_number: 2.18
- half_field_deg: 35.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
including the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is 4.139
mm at f/2.18, with a half field of 35.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.209 | air | stop |
| 2 | 1.52401 | 0.729 | 1.54488 / 54.87 | element 1, asphere |
| 3 | -11.57505 | 0.047 | air | asphere |
| 4 | -138.71119 | 0.274 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 2.61826 | 0.471 | air | asphere |
| 6 | -57.57968 | 0.276 | 1.63351 / 23.63 | element 3, asphere |
| 7 | -271.51584 | 0.299 | air | asphere |
| 8 | -2.35547 | 0.684 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -1.01168 | 0.29 | air | asphere |
| 10 | 3.28275 | 0.304 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 0.97425 | 0.543 | air | asphere |
| 12 | infinity | 0.3 | 1.567 / 37.8 |  |
| 13 | infinity | 0.613 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.04307281 | 1.6348903E-01 | -3.4678272E+00 | 3.498889E+01 | -2.24077E+02 | 9.8656539E+02 | -3.0960435E+03 | 7.0765117E+03 |
| 3 | 5.6542987 | -1.3679343E-01 | 7.5202576E-01 | -3.4765499E+00 | 9.2773815E+00 | -9.5296305E+00 | -4.3251292E+00 | 1.2913746E+01 |
| 4 | -348648.51 | -2.2815602E-01 | 1.9918646E-01 | 9.7477404E+00 | -9.0054249E+01 | 4.4140898E+02 | -1.4139516E+03 | 3.2059061E+03 |
| 5 | 2.2612672 | -1.3619068E-01 | 6.3636562E-01 | -1.6239245E+00 | 6.0728193E-01 | 7.6905262E+00 | -1.5547762E+01 | 7.3122848E+00 |
| 6 | -73713.646 | -1.260401E-01 | -1.7936376E+00 | 6.349688E+00 | -6.537633E+00 | -9.0683285E+00 | 2.3128188E+01 | -7.2272425E+00 |
| 7 | 54012.271 | -5.5727277E-01 | 3.8564283E+00 | -2.5871574E+01 | 1.1917078E+02 | -3.9340289E+02 | 9.4991078E+02 | -1.6905133E+03 |
| 8 | -10.5099829 | -2.5235548E-01 | 1.2373107E+00 | -7.6004956E+00 | 3.1971422E+01 | -9.3141707E+01 | 1.9618604E+02 | -3.0446229E+02 |
| 9 | -3.0389666 | -1.6164896E-01 | -3.2497259E-01 | 4.3722788E+00 | -1.8530587E+01 | 4.8222786E+01 | -8.7567101E+01 | 1.1651562E+02 |
| 10 | -166.72002 | -1.9063779E-02 | -9.7324757E-01 | 3.4379313E+00 | -7.9817056E+00 | 1.4356914E+01 | -1.9322405E+01 | 1.8943052E+01 |
| 11 | -4.0923806 | -7.5704447E-01 | 1.533E+00 | -2.1644119E+00 | 3.2747069E+00 | -4.9851703E+00 | 6.0673709E+00 | -5.3967187E+00 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 2 | -1.1895631E+04 | 1.4624047E+04 | -1.2810297E+04 | 7.561616E+03 | -2.6869927E+03 | 4.3258592E+02 |
| 3 | -3.2409863E+00 | 1.4156147E+01 | -5.4297023E+01 | 6.1981002E+01 | -2.8155076E+01 | 4.0367055E+00 |
| 4 | -5.3234557E+03 | 6.4837268E+03 | -5.6368855E+03 | 3.2959974E+03 | -1.15429E+03 | 1.8191954E+02 |
| 5 | 8.0506654E-01 | 1.1688719E+01 | -1.5188077E+01 | -3.0517087E+00 | 9.6988434E+00 | -2.75649E+00 |
| 6 | -9.3489638E+00 | -1.2176223E+01 | 3.3605054E+01 | -2.0739231E+01 | 3.6357498E+00 | 3.9194873E-02 |
| 7 | 2.2102182E+03 | -2.0923027E+03 | 1.392248E+03 | -6.1627168E+02 | 1.6281934E+02 | -1.9479787E+01 |
| 8 | 3.4847287E+02 | -2.9104607E+02 | 1.7326568E+02 | -7.0009068E+01 | 1.7264197E+01 | -1.9631923E+00 |
| 9 | -1.1462264E+02 | 8.2166153E+01 | -4.1540002E+01 | 1.397051E+01 | -2.7892767E+00 | 2.4808804E-01 |
| 10 | -1.3378672E+01 | 6.7106462E+00 | -2.3250452E+00 | 5.2826702E-01 | -7.0917292E-02 | 4.2839898E-03 |
| 11 | 3.4438445E+00 | -1.562236E+00 | 4.9290136E-01 | -1.0300533E-01 | 1.2828614E-02 | -7.2044766E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.139 | mm | 0.0166 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.521 | mm | 0.0202 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.053 | mm | 0.0324 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -115.41 | mm | 0.923 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.759 | mm | 0.0221 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.666 | mm | 0.0213 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.358 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
