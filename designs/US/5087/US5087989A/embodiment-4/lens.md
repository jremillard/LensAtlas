# Endoscope objective, 6 elements, 1 mm, f/2.2

- lens: US5087989A/embodiment-4
- source: US5087989A
- example: Embodiment 4 in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.2
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective optical system for
endoscopes". It has 6 elements and 2 aspheric surfaces. The focal length is 1 mm at f/2.2, with a
half field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 15.8785 from surface 1.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.694 | 0.5954 | 1.51633 / 64.15 | element 1, asphere |
| 2 | 0.9778 | 0.6219 | air |  |
| 3 | infinity | 1.0586 | 1.84666 / 23.78 |  |
| 4 | infinity | 0.1323 | air | stop |
| 5 | 7.2697 | 0.5293 | 1.84666 / 23.78 | element 2 |
| 6 | 1.9319 | 1.1909 | 1.72916 / 54.68 | element 3 |
| 7 | -2.7086 | 0.1323 | air |  |
| 8 | infinity | 1.4555 | 1.56384 / 60.69 | element 4 |
| 9 | -1.5878 | 0.3308 | air | asphere |
| 10 | 5.5336 | 1.8525 | 1.72916 / 54.68 | element 5 |
| 11 | -2.1806 | 1.1247 | 1.84666 / 23.78 | element 6 |
| 12 | infinity | -0.0003760499 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 4.1617E-02 | -8.4961E-03 | 9.1618E-04 |
| 9 | -1.151 | 4.9519E-03 | 6.1943E-03 | -1.3154E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 4 in text.md |
| ih | image height of the chief ray, magnitude | 60 deg | 1.38 | mm | 0.0276 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is printed. The last thickness is calculated from it.
- The patent uses a formula in which a sphere has P = 1. The conic constant K of this table is that
  number minus 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
