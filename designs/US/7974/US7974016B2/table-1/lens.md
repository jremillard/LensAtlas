# Phone camera lens, 4 elements

- lens: US7974016B2/table-1
- source: US7974016B2
- example: the embodiment, tables 1 and 2, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A lens of four plastic and glass elements by Young Optics Inc. from the patent "Fixed focus lens",
for the camera of a mobile phone.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.02 | air | aperture stop |
| 2 | 3.22 | 0.7 | 1.515 / 63.6 | element 1, asphere |
| 3 | -2.13 | 0.05 | air | asphere |
| 4 | 4.6 | 0.4 | 1.632 / 23.4 | element 2, asphere |
| 5 | 1.73 | 0.75 | air | asphere |
| 6 | -1.03 | 0.49 | 1.525 / 56.2 | element 3, asphere |
| 7 | -0.89 | 0.06 | air | asphere |
| 8 | 1.79 | 0.56 | 1.525 / 56.2 | element 4, asphere |
| 9 | 1.1 | 0.63 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 | filter plate |
| 11 | infinity | 0.9378385 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -24 | -4.458E-02 | 5.2449E-02 | -4.7809E-01 | 7.95715E-01 | -1.41644E+00 | 1.328952E+00 |
| 3 | -0.16 | -1.1605E-01 | 8.1912E-02 | -2.0224E-01 | 3.01394E-01 | -2.4177E-01 | 1.9823E-02 |
| 4 | -106 | 3.3189E-02 | -4.049E-02 | 1.0122E-01 | 5.141E-03 | -4.308E-02 | -9.56E-03 |
| 5 | 0.04 | -3.956E-02 | -1.768E-02 | 6.9187E-02 | -4.504E-02 | 5.8038E-02 | -4.56E-02 |
| 6 | -4.8 | -1.605E-01 | 1.3024E-01 | 2.1009E-02 | -4.462E-02 | 1.6977E-02 | -2.8E-04 |
| 7 | -2.9 | -1.2311E-01 | 7.3594E-02 | 8.079E-03 | 9.181E-03 | -3.69E-03 | -1.11E-03 |
| 8 | -9.5 | -8.519E-02 | 3.1995E-02 | -6.26E-03 | -5.2E-04 | 4.31E-04 | -4.76E-05 |
| 9 | -7 | -7.875E-02 | 2.8392E-02 | -9.41E-03 | 1.919E-03 | -2.4E-04 | 1.28E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 1.43 | mm | 0.5 | printed | from the condition 0.45 > BFL/TTL > 0.35 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length and the distance from the filter plate to the image are not printed. The
  calculated focal length is 3.894 mm and the light is sharp 0.938 mm behind the plate.
- The distance from the last lens to the image is then 0.35 of the total length, inside the range
  0.35 to 0.45 of the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
