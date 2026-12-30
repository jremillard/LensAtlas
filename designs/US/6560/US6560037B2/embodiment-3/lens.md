# Phone camera lens, 1 elements, 1.509 mm, f/2.8

- lens: US6560037B2/embodiment-3
- source: US6560037B2
- example: Table 3, in text.md
- type: phone camera lens
- elements: 1
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.509
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A phone camera lens by Milestone Co., Ltd. from the patent "Image pickup lens system". It has 1
elements and 1 aspheric surface. The focal length is 1.509 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | infinity | 0.9 | 1.53 / 56 | element 1 |
| 3 | -0.8 | 1.509434 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 5.5E-01 | -1.57E+00 | 2.43E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.509 | mm | 0.00604 | printed | Table 3, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table also lists a second diaphragm S2 directly behind the lens and a cover glass 0.50 mm
  thick, 1.00 mm behind it. The patent prints no index for the cover glass, so it is left out; with
  it the image lies about 0.17 mm further back.
- The table was read by an AI from the text of the patent and traced before it was taken.
