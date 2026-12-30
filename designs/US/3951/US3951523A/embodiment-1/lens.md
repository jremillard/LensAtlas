# Camera lens, 4 elements, 1 mm, f/5.6

- lens: US3951523A/embodiment-1
- source: US3951523A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 5.6
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Photographic lens system with a short
overall length". It has 4 elements and 1 aspheric surface. The focal length is 1 mm at f/5.6, with a
half field of 31 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- All lengths are given for a shortest focal length of 1.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 4. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.2008 | 0.076 | 1.58267 / 46.3 | element 1 |
| 2 | -0.5814 | 0.017 | 1.8363 / 30.4 | element 2 |
| 3 | 0.4384 | 0.097 | air |  |
| 4 | 2.7475 | 0.038 | 1.6668 / 33 | element 3 |
| 5 | -0.6844 | 0.123 | air |  |
| 6 | -0.1366 | 0.029 | 1.60311 / 60.7 | element 4 |
| 7 | -0.2199 | 0.506 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 3.489E+00 | -1.056E+03 | 4.635E+04 | -1.147E+06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 1 in text.md |
| bf | paraxial focus from the last surface |  | 0.506 | mm | 0.004 | printed | Embodiment 1 in text.md |
| last_lens | focal length of the last lens, surfaces 6 and 7 |  | -0.689 | mm | 0.003 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 4 as the stop is a choice, not from the patent: with it the picture is sharp up to the
  edge, with the first surface as the stop it is not.
- The image distance is the printed overall length 0.886 minus the length of the lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
