# Camera lens, 3 elements, 3.89 mm, f/2.5

- lens: US5812327A/embodiment-1
- source: US5812327A
- example: Table 1 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.89
- f_number: 2.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Hinode Co., Ltd. from the patent "Imaging lens". It has 3 elements and 3 aspheric
surfaces. The focal length is 3.89 mm at f/2.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 3.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.618 | 3.65 | 1.583 / 30 | element 1 |
| 2 | 1.656 | 1.4 | air | asphere |
| 3 | infinity | 0.8 | air | stop |
| 4 | 4.889 | 2.15 | 1.491 / 57.8 | element 2, asphere |
| 5 | -2.105 | 4.4 | air | asphere |
| 6 | infinity | 0.55 | 1.52 | element 3 |
| 7 | infinity | 1.231834 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.27284 | -1.4602E-02 | 1.8137E-02 | -5.0404E-03 | -1.8991E-03 |
| 4 | -10.373 | -6.192E-03 | 3.8074E-03 | -3.4704E-04 | -7.1533E-05 |
| 5 | -0.43765 | -3.8381E-05 | 5.0146E-03 | -1.6226E-03 | 2.3966E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.89 | mm | 0.0156 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The field is not printed as an angle. The curves of astigmatism and distortion go to 3 mm beside
  the axis, says the text.
- Behind the cover glass the paraxial focus lies at 1.232 mm. The patent does not print this
  distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
