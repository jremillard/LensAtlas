# Camera lens, 13 elements, 56.66 mm, f/1.87

- lens: US12613397B2/example-8
- source: US12613397B2
- example: Example 8, TABLE-US-00022 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 56.66
- f_number: 1.87
- half_field_deg: 26.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
13 elements and 4 aspheric surfaces. The focal length is 56.66 mm at f/1.87, with a half field of
26.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -55.4781 | 1.5005 | 1.71597 / 29.2 | element 1 |
| 2 | 52.6357 | 4.3066 | air |  |
| 3 | 68.8911 | 6.9165 | 1.90277 / 37.58 | element 2 |
| 4 | -65.6648 | 9.22 | air |  |
| 5 | 51.452 | 5.3294 | 1.53775 / 74.7 | element 3 |
| 6 | -208.6059 | 2.2852 | air |  |
| 7 | 5943.6545 | 1.2104 | 1.7888 / 28.43 | element 4 |
| 8 | 26.573 | 4.4173 | 2.00272 / 19.32 | element 5 |
| 9 | 63.0765 | 4.8695 | air |  |
| 10 | infinity | 6.6395 | air | stop |
| 11 | -23.8573 | 1.5003 | 1.80139 / 45.45 | element 6, asphere |
| 12 | -23.984 | 0.8152 | air | asphere |
| 13 | -33.0768 | 1.27 | 1.62305 / 35.7 | element 7 |
| 14 | 49.3561 | 8.1326 | 1.71698 / 55.65 | element 8 |
| 15 | -30.7939 | 0.5002 | air |  |
| 16 | -49.8275 | 1.2501 | 1.61346 / 37.01 | element 9 |
| 17 | 46.366 | 11.6144 | 1.56907 / 71.3 | element 10 |
| 18 | -31.5431 | 2.2 | air |  |
| 19 | 158.7683 | 5.314 | 1.68948 / 31.02 | element 11, asphere |
| 20 | 238.5368 | 8.0513 | air | asphere |
| 21 | -41.9442 | 1.5105 | 1.738 / 32.33 | element 12 |
| 22 | 70.9843 | 6.6239 | 2.0509 / 26.94 | element 13 |
| 23 | -209.1484 | 20.3478 | air |  |
| 24 | infinity | 3.2 | 1.5168 / 64.2 |  |
| 25 | infinity | 1.0994 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 11 | 0 | 2.3141499E-05 | 2.0476056E-07 | 5.1639404E-10 | -6.565674E-12 | -1.562573E-14 | 1.3301247E-16 | 3.9338744E-19 |
| 12 | 0 | 3.5040371E-05 | 1.8774222E-07 | 6.8988986E-10 | -7.1573836E-12 | -7.1690268E-16 | 5.8424761E-17 | 5.0949835E-20 |
| 19 | 0 | 1.0901635E-05 | 4.9742889E-09 | 2.9537492E-11 | -8.606028E-14 | 1.3753977E-16 | 6.5295193E-20 | -2.5358679E-22 |
| 20 | 0 | 1.0972604E-05 | 2.745916E-09 | 6.9726952E-11 | -1.9723645E-13 | 2.1742531E-16 | 6.9093173E-19 | -8.4826027E-22 |

| surface | A18 | A20 |
|---|---|---|
| 11 | -3.2855806E-21 | 4.5982792E-24 |
| 12 | 9.8202667E-23 | -2.1816972E-24 |
| 19 | -2.0567368E-25 | 6.5435938E-28 |
| 20 | -3.2467257E-24 | 6.1122298E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 56.66 | mm | 0.227 | printed | TABLE-US-00022 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 23.56 | mm | 0.0942 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
