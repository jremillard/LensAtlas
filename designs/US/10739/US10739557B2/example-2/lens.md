# Camera lens, 10 elements, 18.627 mm, f/2.07

- lens: US10739557B2/example-2
- source: US10739557B2
- example: Example 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.627
- f_number: 2.07
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
10 elements and 4 aspheric surfaces. The focal length is 18.627 mm at f/2.07, with a half field of
37.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.06788 | 1.988 | 1.5168 / 64.2 | element 1 |
| 2 | 14.2069 | 5.934 | air |  |
| 3 | 39.55777 | 1.691 | 1.497 / 81.61 | element 2 |
| 4 | 15.67577 | 9.992 | air |  |
| 5 | 22.70448 | 4.306 | 1.883 / 40.76 | element 3 |
| 6 | -21.54851 | 1.238 | 1.75211 / 25.05 | element 4 |
| 7 | -70.96819 | 3.514 | air |  |
| 8 | infinity | 2.219 | air | stop |
| 9 | -19.61047 | 0.898 | 1.60342 / 38.03 | element 5 |
| 10 | 11.14175 | 4.25 | 1.64 / 60.08 | element 6 |
| 11 | -43.93048 | 0.578 | air |  |
| 12 | -719.59768 | 3.393 | 1.7645 / 49.1 | element 7, asphere |
| 13 | -14.90235 | 2.154 | air | asphere |
| 14 | -8.78969 | 1.906 | 1.8061 / 40.73 | element 8, asphere |
| 15 | -13.8378 | 3.958 | air | asphere |
| 16 | -30.14759 | 1.898 | 1.84666 / 23.78 | element 9 |
| 17 | 124.85824 | 0.132 | air |  |
| 18 | 64.762 | 5.05 | 1.8515 / 40.78 | element 10 |
| 19 | -29.32555 | 8 | air |  |
| 20 | infinity | 2.8 | 1.5168 / 64.2 |  |
| 21 | infinity | 2.693 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 12 | -1 | 4.9559277E-04 | -5.930694E-04 | 2.2240816E-04 | -1.7321939E-05 | -3.1437967E-05 | 1.1305927E-05 | 7.2750776E-07 |
| 13 | -1 | -1.0416337E-04 | 1.3870281E-04 | -1.7143128E-04 | 7.9668894E-05 | -4.5201255E-06 | -1.5317544E-05 | 9.4766236E-06 |
| 14 | -1 | -6.0564423E-05 | 7.3532026E-04 | 1.760138E-04 | -1.2269413E-04 | 3.3437465E-05 | -1.6296313E-07 | -2.550472E-06 |
| 15 | -1 | 8.4238914E-04 | -2.9024247E-04 | 5.457766E-04 | -1.3091175E-04 | -1.5469751E-05 | 1.6882054E-05 | -4.0287859E-06 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 12 | -1.0859241E-06 | 1.0456371E-07 | 4.7516721E-08 | -9.25397E-09 | -8.6614756E-10 | 3.0472556E-10 | 1.185147E-12 |
| 13 | -3.7036848E-06 | 1.3391887E-06 | -4.4634727E-07 | 1.1736222E-07 | -2.2739213E-08 | 3.2757122E-09 | -3.6192125E-10 |
| 14 | 6.8715294E-07 | -7.4594054E-08 | 7.0671981E-09 | -2.7632889E-09 | 7.0692737E-10 | -8.6496388E-11 | 4.9975128E-12 |
| 15 | 5.2790409E-07 | -1.3678808E-07 | 5.1153129E-08 | -1.1067341E-08 | 1.3558797E-09 | -1.0740143E-10 | 8.0807111E-12 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 12 | -5.0141882E-12 | 2.1851128E-13 | 3.1308246E-14 | -2.2040173E-15 |
| 13 | 3.0560721E-11 | -1.8006678E-12 | 5.9847929E-14 | -6.7011362E-16 |
| 14 | -1.221246E-13 | 7.772529E-15 | -9.9911079E-16 | 3.7621798E-17 |
| 15 | -6.8825761E-13 | 3.6705975E-14 | -3.5355871E-16 | -2.8476561E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.627 | mm | 0.0745 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 12.539 | mm | 0.0502 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
