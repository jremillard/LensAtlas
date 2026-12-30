# Endoscope objective, 8 elements, 1 mm, f/2.5

- lens: US5087989A/embodiment-5
- source: US5087989A
- example: Embodiment 5 in text.md
- type: endoscope objective
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.5
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective optical system for
endoscopes". It has 8 elements and 2 aspheric surfaces. The focal length is 1 mm at f/2.5, with a
half field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 21.1249 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.6019 | 0.7922 | 1.51633 / 64.15 | element 1, asphere |
| 2 | 1.1795 | 0.933 | air |  |
| 3 | infinity | 0.9682 | 1.84666 / 23.78 | element 2 |
| 4 | -2.8675 | 0.5281 | 1.72916 / 54.68 | element 3 |
| 5 | infinity | 0.176 | air | stop |
| 6 | -46.4859 | 0.7042 | 1.84666 / 23.78 | element 4 |
| 7 | 2.8167 | 1.5844 | 1.72916 / 54.68 | element 5 |
| 8 | -2.52 | 0.176 | air |  |
| 9 | 11.4722 | 1.5844 | 1.56384 / 60.69 | element 6 |
| 10 | -1.7604 | 0.4401 | air | asphere |
| 11 | 11.9467 | 1.9364 | 1.72916 / 54.68 | element 7 |
| 12 | -2.8167 | 0.7042 | 1.84666 / 23.78 | element 8 |
| 13 | infinity | 9.4235e-06 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 2.0752E-02 | -2.4468E-03 | 2.5107E-04 |
| 10 | -2.3114 | -4.7686E-03 | 2.803E-03 | -2.8628E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 5 in text.md |
| ih | image height of the chief ray, magnitude | 60 deg | 1.7 | mm | 0.034 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is printed. The last thickness is calculated from it.
- The patent uses a formula in which a sphere has P = 1. The conic constant K of this table is that
  number minus 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
