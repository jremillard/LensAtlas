# Wide-angle lens, 10 elements, 5.151 mm, f/2.74

- lens: US10156696B2/example-4
- source: US10156696B2
- example: Example 4, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.151
- f_number: 2.74
- half_field_deg: 48
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 10 elements and 4 aspheric surfaces. The focal length is 5.151 mm at f/2.74, with a half field
of 48 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 48.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.59061 | 2 | 1.85 / 43 | element 1 |
| 2 | 10.72261 | 3.32 | air |  |
| 3 | -583.05777 | 3.453 | 1.61881 / 63.85 | element 2, asphere |
| 4 | 10.18849 | 2.405 | air | asphere |
| 5 | 29.12987 | 3.576 | 1.65615 / 33.13 | element 3 |
| 6 | -40.23407 | 0.2 | air |  |
| 7 | 72.739 | 1 | 1.85 / 43 | element 4 |
| 8 | 9.21576 | 2.951 | air |  |
| 9 | 20.52504 | 8.184 | 1.57859 / 40.26 | element 5 |
| 10 | -14.69801 | 6.732 | air |  |
| 11 | infinity | 2.693 | air | stop |
| 12 | 32.28954 | 5.831 | 1.53527 / 48.39 | element 6 |
| 13 | -16.33151 | 0.2 | air |  |
| 14 | 271.71087 | 0.984 | 1.84999 / 37.42 | element 7 |
| 15 | 13.55938 | 0.2 | air |  |
| 16 | 11.88979 | 6.87 | 1.497 / 81.61 | element 8 |
| 17 | -8.84886 | 1 | 1.84999 / 24.6 | element 9 |
| 18 | -23.61028 | 0.2 | air |  |
| 19 | 18.33481 | 3.522 | 1.6779 / 54.89 | element 10, asphere |
| 20 | -52.65836 | 5 | air | asphere |
| 21 | infinity | 1 | 1.51633 / 64.14 |  |
| 22 | infinity | 5.343 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -6.9388939E-19 | 7.687154E-04 | 1.6840893E-04 | -1.1664538E-04 | 2.3237678E-05 | -2.1482811E-08 | -8.390347E-07 |
| 4 | 0 | 4.0657581E-18 | 1.1909668E-03 | -1.2778413E-04 | 4.9057285E-05 | -5.6774599E-05 | 2.2141979E-05 | -4.6062874E-07 |
| 19 | 0 | -3.7947076E-19 | -8.9895394E-05 | 4.5252741E-05 | -1.1773268E-05 | -6.7437778E-07 | 6.5234617E-07 | 2.0046525E-08 |
| 20 | 0 | 2.6020852E-19 | -9.3382608E-05 | 9.3995131E-05 | -1.1766785E-05 | -5.7989389E-06 | 1.3098721E-06 | 2.2111807E-07 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | 1.141283E-07 | 7.8173996E-09 | -2.9410237E-09 | 9.9891637E-11 | 3.1089599E-11 | -2.787551E-12 | -1.1367994E-13 |
| 4 | -1.6847078E-06 | 2.8335744E-07 | 4.2026405E-08 | -1.3449225E-08 | -1.3771446E-10 | 2.8291896E-10 | -1.156715E-11 |
| 19 | -2.4690616E-08 | -1.004883E-09 | 6.9573624E-10 | 1.8008575E-11 | -1.2346607E-11 | -1.1371194E-13 | 1.2830328E-13 |
| 20 | -6.0876563E-08 | -5.1250399E-09 | 1.5522888E-09 | 7.5201837E-11 | -2.3718204E-11 | -6.9014152E-13 | 2.1592181E-13 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 2.2401598E-14 | -3.175609E-16 | -6.3204598E-17 | 2.4717007E-18 |
| 4 | -2.8747802E-12 | 1.965422E-13 | 1.1493007E-14 | -9.8888803E-16 |
| 19 | -7.1039614E-17 | -7.2248905E-16 | 2.2373975E-18 | 1.7146947E-18 |
| 20 | 3.6374408E-15 | -1.0761763E-15 | -8.4047408E-18 | 2.2511307E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.151 | mm | 0.0206 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
