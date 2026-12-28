# Wide-angle lens, 7 elements, 1.08 mm, f/1.9

- lens: US9823445B2/embodiment-5
- source: US9823445B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.08
- f_number: 1.9
- half_field_deg: 94.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens assembly,
image capturing unit and electronic device". It has 7 elements and 10 aspheric surfaces. The focal
length is 1.08 mm at f/1.9, with a half field of 94.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 94.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.98 | 1.05 | 1.589 / 61.3 | element 1 |
| 2 | 2.996 | 1.912 | air |  |
| 3 | -23.584 | 0.65 | 1.544 / 55.9 | element 2, asphere |
| 4 | 1.578 | 1.15 | air | asphere |
| 5 | -2.515 | 0.65 | 1.544 / 55.9 | element 3, asphere |
| 6 | -20.061 | 0.05 | air | asphere |
| 7 | 3.096 | 1.58 | 1.583 / 30.2 | element 4, asphere |
| 8 | -3.931 | -0.05 | air | asphere |
| 9 | infinity | 0.12 | air | stop |
| 10 | 2.062 | 0.954 | 1.65 / 21.5 | element 5, asphere |
| 11 | 0.709 | 0.01 | 1.514 / 38.8 | element 6, asphere |
| 12 | 0.592 | 2.247 | 1.544 / 55.9 | element 7, asphere |
| 13 | -2.461 | 0.8 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.2 | air |  |
| 16 | infinity | 0.4 | 1.517 / 64.2 |  |
| 17 | infinity | 0.457 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 11.803 | 2.3802E-03 | 1.6617E-03 | -2.0167E-04 | 1.2094E-05 | 0 |
| 4 | 0.21732 | -6.5399E-02 | 5.7339E-03 | -7.3204E-03 | 2.0883E-03 | 0 |
| 5 | -15.535 | -2.5079E-01 | 1.5608E-01 | -4.8266E-02 | 3.7221E-03 | 0 |
| 6 | 90 | -5.8486E-02 | 4.3632E-02 | -2.0412E-02 | 1.9071E-03 | 0 |
| 7 | 0.70051 | 2.0236E-02 | -3.1239E-02 | 6.7073E-03 | -2.2735E-03 | 0 |
| 8 | -8.4256 | -3.6017E-02 | 3.5178E-02 | -3.9444E-02 | 1.5841E-02 | 0 |
| 10 | -0.87038 | -5.0231E-02 | 5.2399E-02 | -7.1202E-02 | 5.1794E-02 | -1.5447E-02 |
| 11 | -0.78615 | -2.3087E-01 | 4.1827E-01 | -6.4824E-01 | 4.8141E-01 | -1.3515E-01 |
| 12 | -3.5314 | 4.6334E-01 | -3.4821E-02 | -7.4039E-01 | 8.4436E-01 | -2.7438E-01 |
| 13 | -11.968 | -5.4384E-02 | 4.9935E-02 | -2.5874E-02 | 7.1057E-03 | -9.9491E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.08 | mm | 0.006 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.88 | mm | 0.055 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.7 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.36 | mm | 0.0429 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.24 | mm | 0.0259 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.3 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 1.19 | mm | 0.00952 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
