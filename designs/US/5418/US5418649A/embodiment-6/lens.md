# Endoscope objective, 3 elements, 1.029 mm, f/2.027

- lens: US5418649A/embodiment-6
- source: US5418649A
- example: Embodiment 6 in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.029
- f_number: 2.027
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 3 elements and 1 aspheric surface. The focal length is 1.029 mm at f/2.027, with
a half field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 21.4231 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4166 | 1.883 / 40.78 | element 1 |
| 2 | 1.1761 | 0.7303 | air |  |
| 3 | infinity | 0.0357 | air | stop |
| 4 | 3.2498 | 1.4366 | 1.56384 / 60.69 | element 2 |
| 5 | -1.1668 | 0.5248 | air | asphere |
| 6 | 2.0941 | 2.8941 | 1.56873 / 63.16 | element 3 |
| 7 | infinity | 0.007683366 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|---|
| 5 | -1.0292 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.029 | mm | 0.00412 | printed | Embodiment 6 in text.md |
| ih | image height of the chief ray, magnitude | 60 deg | 0.8926 | mm | 0.0179 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is printed. The last thickness is calculated from it.
- The patent uses a formula in which a sphere has P = 1. The conic constant K of this table is that
  number minus 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
