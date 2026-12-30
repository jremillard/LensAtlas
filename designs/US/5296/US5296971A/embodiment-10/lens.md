# Endoscope objective, 4 elements, 1 mm, f/2.494

- lens: US5296971A/embodiment-10
- source: US5296971A
- example: Embodiment 10 in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.494
- half_field_deg: 57
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 4 elements and 1 aspheric surface. The focal length is 1 mm at f/2.494, with a
half field of 57 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 57 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3002 | 1.883 / 40.78 | element 1 |
| 2 | 0.9103 | 0.5205 | air | asphere |
| 3 | 3.9628 | 1.2467 | 1.72916 / 54.68 | element 2 |
| 4 | -1.2961 | 0.079 | air |  |
| 5 | infinity | 0.316 | 1.52287 / 59.89 | stop |
| 6 | infinity | 0.0237 | air |  |
| 7 | infinity | 0.4897 | 1.52 / 74 |  |
| 8 | infinity | 0.079 | air |  |
| 9 | 1.7906 | 0.8284 | 1.6968 / 55.52 | element 3 |
| 10 | -1.0424 | 0.2079 | 1.84666 / 23.78 | element 4 |
| 11 | -12.3458 | 0.079 | air |  |
| 12 | infinity | 0.316 | 1.52287 / 59.89 |  |
| 13 | infinity | 0.3474 | air |  |
| 14 | infinity | 0.7899 | 1.51633 / 64.15 |  |
| 15 | infinity | -0.09807952 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 2.9486E-01 | 1.3571E-01 | 2.3763E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints IH = 0.8103 for the height of the image at 57 degrees. The calculated height is
  0.7965 for an object at infinity and 0.8283 for one 10 mm away. An endoscope works close to the
  object, but the text prints no distance, so the height is not compared.
- The patent uses a formula in which a sphere has P = 1. The conic constant K of this table is that
  number minus 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
