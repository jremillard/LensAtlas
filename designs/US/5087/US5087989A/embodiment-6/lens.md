# Endoscope objective, 8 elements, 1 mm, f/2.5

- lens: US5087989A/embodiment-6
- source: US5087989A
- example: Embodiment 6 in text.md
- type: endoscope objective
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.5
- half_field_deg: 75
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective optical system for
endoscopes". It has 8 elements and 2 aspheric surfaces. The focal length is 1 mm at f/2.5, with a
half field of 75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 16.3854 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 75 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.6554 | 1.51633 / 64.15 | element 1, asphere |
| 2 | 1.2289 | 0.6882 | air |  |
| 3 | infinity | 0.8193 | 1.84666 / 23.78 | element 2 |
| 4 | -2.4578 | 0.4916 | 1.72916 / 54.68 | element 3 |
| 5 | infinity | 0.1639 | air | stop |
| 6 | -8.8535 | 0.4916 | 1.84666 / 23.78 | element 4 |
| 7 | 4.812 | 1.147 | 1.72916 / 54.68 | element 5 |
| 8 | -2.0374 | 0.1639 | air |  |
| 9 | infinity | 1.4747 | 1.56384 / 60.69 | element 6 |
| 10 | -1.9662 | 0.4096 | air | asphere |
| 11 | 4.4073 | 1.9662 | 1.72916 / 54.68 | element 7 |
| 12 | -2.6217 | 0.8894 | 1.84666 / 23.78 | element 8 |
| 13 | infinity | -1.46906e-05 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.3321E-02 | -1.0218E-03 | 3.8431E-05 |
| 10 | -1.4609 | 3.7605E-04 | 5.7002E-04 | 9.8785E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 6 in text.md |
| ih | image height of the chief ray, magnitude | 75 deg | 1.58 | mm | 0.0316 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is printed. The last thickness is calculated from it.
- The patent uses a formula in which a sphere has P = 1. The conic constant K of this table is that
  number minus 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
