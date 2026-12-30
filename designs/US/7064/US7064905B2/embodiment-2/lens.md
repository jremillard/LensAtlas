# Camera lens, 3 elements, 5.83 mm, f/2.89

- lens: US7064905B2/embodiment-2
- source: US7064905B2
- example: Embodiment 2 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.83
- f_number: 2.89
- half_field_deg: 31.7
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nidec Copal Corporation from the patent "Imaging lens". It has 3 elements and 4
aspheric surfaces. The focal length is 5.83 mm at f/2.89, with a half field of 31.7 degrees.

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
- Half field: 31.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 2.701 | 1.05 | 1.48749 / 70.2 | element 1 |
| 3 | 59.221 | 1.278 | air |  |
| 4 | -2.15 | 1.394 | 1.50914 / 56.4 | element 2, asphere |
| 5 | -1.396 | 0.1 | air | asphere |
| 6 | -22.638 | 1.996 | 1.58385 / 30.3 | element 3, asphere |
| 7 | 2.906 | 0.85 | air | asphere |
| 8 | infinity | 0.5 | 1.5168 / 64.2 | filter |
| 9 | infinity | 0.65 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -5.10685 | -8.5084519E-02 | 1.3805938E-02 | 1.2285089E-03 | 7.7078745E-04 | -2.6802678E-04 |
| 5 | -1 | 2.4149207E-03 | -2.3264192E-03 | 1.6797172E-03 | 1.6064767E-06 | 5.4462375E-06 |
| 6 | 15.6869 | -2.2045978E-02 | 5.8080814E-03 | -6.8116022E-04 | -6.0302413E-06 | -5.6936882E-08 |
| 7 | -8.107814 | -1.7520637E-02 | 1.7388231E-03 | -1.1586868E-04 | 2.4059919E-06 | 4.3070062E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.83 | mm | 0.0233 | printed | Embodiment 2 in text.md |
| bf | paraxial focus from the last surface |  | 0.65 | mm | 0.03 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
