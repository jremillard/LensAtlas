# Camera lens, 6 elements, 0.99 mm

- lens: US9019634B2/example-16
- source: US9019634B2
- example: Example 16, TABLE-US-00016 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.99
- f_number: 2
- half_field_deg: 102.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements and 6 aspheric surfaces. The focal length is 0.99 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 102.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.1124 | 1.6501 | 1.883 / 40.8 | element 1 |
| 2 | 4.0933 | 2.99994 | air |  |
| 3 | 33.6358 | 1.09016 | 1.5339 / 55.9 | element 2, asphere |
| 4 | 1.4401 | 1.3856 | air | asphere |
| 5 | -21.7237 | 1.87072 | 1.6335 / 23.6 | element 3, asphere |
| 6 | -4.5851 | 0.92811 | air | asphere |
| 7 | infinity | 0.22003 | air | stop |
| 8 | 3.7852 | 2.39072 | 1.6779 / 55.3 | element 4 |
| 9 | -3.7298 | 0.43934 | air |  |
| 10 | -2.986 | 0.69063 | 1.9229 / 18.9 | element 5 |
| 11 | 11.7354 | 0.16466 | air |  |
| 12 | 3.2575 | 1.88242 | 1.5339 / 55.9 | element 6, asphere |
| 13 | -1.8817 | 2.12592 | air | asphere |
| 14 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.07249 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 |
|---|---|---|---|---|---|---|---|
| 3 | -1 | 1.1302555E-03 | -5.3976596E-04 | -6.2349115E-04 | -1.1101261E-04 | 2.3248838E-04 | -7.5861402E-05 |
| 4 | -1 | -1.0522044E-02 | -1.2126094E-03 | 1.1514267E-03 | 3.6998641E-03 | 8.0245799E-04 | -4.5300885E-04 |
| 5 | -1 | -7.4230886E-04 | -2.7882029E-03 | 6.3302767E-04 | 1.3127481E-03 | 6.2489482E-04 | -3.0902174E-05 |
| 6 | -1 | -1.0109178E-02 | 6.1935181E-03 | 7.5235935E-04 | -1.2664325E-03 | -8.2892812E-04 | 5.5270229E-04 |
| 12 | -1 | -4.8769728E-03 | -4.8948942E-03 | 5.6024397E-04 | 1.3410211E-03 | 5.9856313E-04 | -1.2329356E-04 |
| 13 | -1 | 1.0047645E-02 | 1.3538766E-02 | 2.5457521E-03 | 4.2529876E-05 | 1.0296145E-04 | 4.4379556E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.99 | mm | 0.006 | printed | TABLE-US-00016 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.4 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
