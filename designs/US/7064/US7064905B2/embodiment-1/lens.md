# Camera lens, 3 elements, 5.94 mm, f/2.89

- lens: US7064905B2/embodiment-1
- source: US7064905B2
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.94
- f_number: 2.89
- half_field_deg: 31.3
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nidec Copal Corporation from the patent "Imaging lens". It has 3 elements and 4
aspheric surfaces. The focal length is 5.94 mm at f/2.89, with a half field of 31.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent uses epsilon = 1 + K for the conic constant.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 2.707 | 1.05 | 1.48749 / 70.2 | element 1 |
| 3 | 52.63 | 1.277 | air |  |
| 4 | -2.149 | 1.396 | 1.50914 / 56.4 | element 2, asphere |
| 5 | -1.396 | 0.1 | air | asphere |
| 6 | -19.224 | 2.012 | 1.58385 / 30.3 | element 3, asphere |
| 7 | 2.968 | 0.85 | air | asphere |
| 8 | infinity | 0.5 | 1.5168 / 64.2 | filter |
| 9 | infinity | 0.71 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -5.14753 | -8.479031E-02 | 1.3803811E-02 | 1.1833418E-03 | 7.6464016E-04 | -2.6368256E-04 |
| 5 | -1 | 2.3608628E-03 | -2.3379751E-03 | 1.6716167E-03 | 2.6270882E-06 | 5.4206846E-06 |
| 6 | 20.93088 | -2.2186825E-02 | 5.820376E-03 | -6.8162648E-04 | -6.5539776E-06 | -1.6562157E-07 |
| 7 | -8.679559 | -1.7670503E-02 | 1.7253962E-03 | -1.1611251E-04 | 2.479807E-06 | 3.8244286E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.94 | mm | 0.0238 | printed | Embodiment 1 in text.md |
| bf | paraxial focus from the last surface |  | 0.71 | mm | 0.03 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
