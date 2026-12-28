# Wide-angle lens, 5 elements, 2.61 mm, f/2.65

- lens: US9435985B2/embodiment-6
- source: US9435985B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.61
- f_number: 2.65
- half_field_deg: 49.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 2.61 mm at f/2.65, with a half field of 49.2 degrees.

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
- Half field: 49.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.081 | 0.332 | 1.639 / 23.5 | element 1, asphere |
| 2 | 8.705 | 0.609 | air | asphere |
| 3 | infinity | 0.065 | air | stop |
| 4 | 5.543 | 0.55 | 1.544 / 55.9 | element 2, asphere |
| 5 | -2.089 | 0.32 | air | asphere |
| 6 | -2.171 | 0.26 | 1.65 / 21.5 | element 3, asphere |
| 7 | 13.039 | 0.05 | air | asphere |
| 8 | -101.024 | 1.081 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.739 | 0.158 | air | asphere |
| 10 | -98.772 | 0.695 | 1.53 / 55.8 | element 5, asphere |
| 11 | 0.878 | 0.65 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.251 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.257 | 1.2431E-01 | -3.5588E-02 | 1.378E-02 | 2.557E-02 | -2.5359E-02 | 1.0396E-02 | 0 |
| 2 | -90 | 2.3467E-01 | -2.1516E-01 | 4.5707E-01 | -5.8611E-01 | 4.6365E-01 | -1.185E-01 | 0 |
| 4 | -90 | -6.3209E-02 | 5.2856E-02 | -1.8814E+00 | 3.0844E+00 | -6.3419E+00 | 0 | 0 |
| 5 | 5.7862 | -2.4442E-01 | 3.3241E-01 | -2.2776E+00 | 4.9253E+00 | -4.4959E+00 | 0 | 0 |
| 6 | -3.0929 | -6.5182E-01 | 1.9611E-01 | 6.9933E-02 | 2.3126E-01 | -3.6995E-02 | 0 | 0 |
| 7 | -35.573 | -3.6566E-01 | 6.4669E-02 | 3.3821E-01 | -3.2452E-01 | 9.2791E-02 | 0 | 0 |
| 8 | -12.339 | 2.5032E-03 | -4.3572E-01 | 9.2147E-01 | -1.051E+00 | 7.2281E-01 | -2.9652E-01 | 5.5596E-02 |
| 9 | -2.2896 | -9.1902E-02 | 5.1264E-02 | -3.3548E-02 | 3.1118E-03 | 1.7492E-02 | -5.5857E-03 | 0 |
| 10 | 70.62 | -2.2455E-02 | -4.9104E-02 | 3.7257E-02 | -1.2332E-02 | 2.3112E-03 | -2.3371E-04 | 9.5769E-06 |
| 11 | -5.0181 | -6.8021E-02 | 2.5305E-02 | -7.3557E-03 | 1.2418E-03 | -1.2552E-04 | 7.5364E-06 | -2.2448E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.61 | mm | 0.0104 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 146.24 | mm | 1.17 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.86 | mm | 0.0229 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.84 | mm | 0.0227 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.36 | mm | 0.0109 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.64 | mm | 0.0131 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
