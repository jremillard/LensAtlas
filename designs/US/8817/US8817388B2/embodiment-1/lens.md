# Phone camera lens, 4 elements, 3.18 mm, f/2.51

- lens: US8817388B2/embodiment-1
- source: US8817388B2
- example: Embodiment 1, Tables 3 and 5, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.184
- f_number: 2.51
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens for phones with four plastic lenses, all faces aspheric. The last lens is thin in the
middle and bends the outer light towards the sensor.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.045 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.305 | 0.604 | 1.531 / 55.8 | element 1, asphere |
| 2 | -9.22 | 0.09 | air | asphere |
| 3 | -9.563 | 0.256 | 1.635 / 24.0 | element 2, asphere |
| 4 | 3.47 | 0.528 | air | asphere |
| 5 | -2.166 | 0.663 | 1.531 / 55.8 | element 3, asphere |
| 6 | -0.863 | 0.276 | air | asphere |
| 7 | 6.531 | 0.333 | 1.531 / 55.8 | element 4, asphere |
| 8 | 0.939 | 0.487 | air | asphere |
| 9 | infinity | 0.3 | 1.517 / 64.2 | filter |
| 10 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.426164 | 2.71019E-02 | -1.48482E-01 | 5.87979E-01 | -1.35082E+00 | 6.70213E-01 | 0 |
| 2 | -184.241 | -2.95355E-02 | -4.86392E-01 | 3.56905E-01 | -4.15418E-01 | 3.15168E-01 | 0 |
| 3 | -0.907546 | 6.33457E-02 | -6.06635E-01 | 1.74126E-01 | 9.13539E-01 | -4.04908E-01 | 0 |
| 4 | 7.02391 | 1.20785E-01 | -3.21712E-01 | 2.62573E-01 | 1.83983E-01 | 6.01569E-03 | 0 |
| 5 | -0.361652 | -4.60603E-01 | 8.54993E-01 | -2.42953E+00 | 2.97221E+00 | -1.40118E+00 | -6.08163E-01 |
| 6 | -2.92191 | -1.42944E-01 | -2.36581E-02 | -3.28798E-02 | 4.59023E-02 | -3.86645E-02 | 4.48264E-02 |
| 7 | -1188.23 | -2.18041E-01 | 2.71431E-02 | 9.37981E-02 | -5.65543E-02 | 1.28967E-02 | -1.07528E-03 |
| 8 | -6.82416 | -1.79606E-01 | 9.34592E-02 | -4.31209E-02 | 1.28191E-02 | -1.95671E-03 | 1.04931E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.184 | mm | 0.0127 | printed | lens table of Embodiment 1, Tables 3 and 5 in text.md |
| total_length | surface 1 to the image |  | 3.837 | mm | 0.01 | printed | Table 2 in text.md: OL |
| im | paraxial image distance from the last surface |  | 0.3 | mm | 0.01 | printed | last thickness of Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The thickness of the first lens is printed as 0.506 in Table 3. It is read as 0.604: only with it
  do the printed focal length (3.184), the printed total length (3.837) and the place of the image
  follow together.
- A8 of surface 2 is printed as 3.56905E+01 in Table 5. It is read as 3.56905E-01. As printed, light
  on the axis is blurred over 0.4 mm.
- The text says that the stop is in front of the first lens or between the first two lenses. The
  file has it between them, in the middle, like embodiment 2.
- The table was read by an AI from the text of the patent and traced before it was taken.
