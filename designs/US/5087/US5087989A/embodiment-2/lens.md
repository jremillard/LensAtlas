# Endoscope objective, 6 elements, 1 mm, f/2.5

- lens: US5087989A/embodiment-2
- source: US5087989A
- example: Embodiment 2 in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.5
- half_field_deg: 55
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective optical system for
endoscopes". It has 6 elements and 2 aspheric surfaces. The focal length is 1 mm at f/2.5, with a
half field of 55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 21.3464 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 55 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.6142 | 0.5692 | 1.51633 / 64.15 | element 1, asphere |
| 2 | 1.4351 | 0.728 | air |  |
| 3 | 3.5843 | 0.8539 | 1.72825 / 28.46 | element 2 |
| 4 | -2.2531 | 0.4269 | 1.72916 / 54.68 | element 3 |
| 5 | 1.597 | 0.1423 | air |  |
| 6 | infinity | 0.0285 | air | stop |
| 7 | 7.5968 | 0.4269 | 1.84666 / 23.78 | element 4 |
| 8 | 2.6975 | 1.1385 | 1.6968 / 55.52 | element 5 |
| 9 | -1.6051 | 0.1423 | air |  |
| 10 | 8.176 | 1.7077 | 1.56384 / 60.69 | element 6 |
| 11 | -1.3632 | 1.567433 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 1.4041E-02 | -1.0308E-03 |
| 11 | -2.0808 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 2 in text.md |
| ih | image height of the chief ray, magnitude | 55 deg | 1.15 | mm | 0.023 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is printed. The last thickness is calculated from it.
- The patent uses a formula in which a sphere has P = 1. The conic constant K of this table is that
  number minus 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
