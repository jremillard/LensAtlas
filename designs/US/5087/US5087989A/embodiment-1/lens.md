# Endoscope objective, 5 elements, 1 mm, f/2.1

- lens: US5087989A/embodiment-1
- source: US5087989A
- example: Embodiment 1 in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.1
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective optical system for
endoscopes". It has 5 elements and 2 aspheric surfaces. The focal length is 1 mm at f/2.1, with a
half field of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 21.5246 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.9349 | 0.574 | 1.51633 / 64.15 | element 1, asphere |
| 2 | 1.1075 | 1.4037 | air |  |
| 3 | infinity | 0.1563 | air | stop |
| 4 | -13.5146 | 0.7294 | 1.72916 / 54.68 | element 2 |
| 5 | -2.6819 | 0.1435 | air |  |
| 6 | infinity | 1.7282 | 1.56384 / 60.69 | element 3 |
| 7 | -1.4361 | 0.3126 | air | asphere |
| 8 | 3.4873 | 1.8005 | 1.72916 / 54.68 | element 4 |
| 9 | -1.9006 | 0.9647 | 1.84666 / 23.78 | element 5 |
| 10 | infinity | 7.16628e-05 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 2.627E-02 | -2.2085E-03 | 1.9168E-04 |
| 7 | -1.2727 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 1 in text.md |
| ih | image height of the chief ray, magnitude | 50 deg | 1.07 | mm | 0.0214 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is printed. The last thickness is calculated from it.
- The patent uses a formula in which a sphere has P = 1. The conic constant K of this table is that
  number minus 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
