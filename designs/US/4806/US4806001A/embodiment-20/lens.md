# Endoscope objective, 6 elements, 1 mm, f/3.035

- lens: US4806001A/embodiment-20
- source: US4806001A
- example: Embodiment 20 in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.035
- half_field_deg: 70.01
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective for an endoscope". It
has 6 elements and 2 aspheric surfaces. The focal length is 1 mm at f/3.035, with a half field of
70.01 degrees.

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
- Half field: 70.01 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.8908 | 0.5105 | 1.883 / 40.78 | element 1 |
| 2 | 1.583 | 2.1049 | air | asphere |
| 3 | 7.1003 | 0.7497 | 1.72342 / 37.95 | element 2 |
| 4 | -6.1767 | 0.0056 | air |  |
| 5 | infinity | 0.1188 | air | stop |
| 6 | 12.6805 | 0.993 | 1.6583 / 57.33 | element 3 |
| 7 | -1.2573 | 0.4084 | 1.80518 / 25.43 | element 4 |
| 8 | -2.0394 | 0.2964 | air |  |
| 9 | -1.4831 | 0.3063 | 1.84666 / 23.78 | element 5 |
| 10 | -1.6611 | 0.1532 | air |  |
| 11 | 8.1827 | 0.7147 | 1.51633 / 64.15 | element 6 |
| 12 | -1.8839 | 1.0291 | air | asphere |
| 13 | infinity | 0.5105 | 1.51633 / 64.15 |  |
| 14 | infinity | -0.0682122 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | 5.9267E-02 | -2.9531E-02 |
| 12 | 0 | 1.0652E-01 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 20 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints IH = 1.6295 for the height of the image at 70.01 degrees. The calculated height
  is 1.6099 for an object at infinity and 1.6349 for one 10 mm away. An endoscope works close to the
  object, but the text prints no distance, so the height is not compared.
- The table was read by an AI from the text of the patent and traced before it was taken.
