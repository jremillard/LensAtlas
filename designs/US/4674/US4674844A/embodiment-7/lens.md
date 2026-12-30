# Endoscope objective, 6 elements, 1 mm, f/3.295

- lens: US4674844A/embodiment-7
- source: US4674844A
- example: Embodiment 7 in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.295
- half_field_deg: 49.5
- wavelength_um: 0.5876
- reading: AI

## Description

A endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for an
endscope". It has 6 elements and 1 aspheric surface. The focal length is 1 mm at f/3.295, with a
half field of 49.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2796 | 1.51633 / 64.15 | element 1, asphere |
| 2 | 0.7952 | 1.4787 | air |  |
| 3 | 5.3878 | 0.5593 | 1.5927 / 35.29 | element 2 |
| 4 | -0.7414 | 0.2237 | 1.834 / 37.16 | element 3 |
| 5 | -1.928 | 0.0559 | air |  |
| 6 | infinity | 0.0559 | air | stop |
| 7 | 1.5169 | 0.2237 | 1.80518 / 25.43 | element 4 |
| 8 | 0.6123 | 0.6152 | 1.56883 / 56.34 | element 5 |
| 9 | -1.0448 | 0.8849 | air |  |
| 10 | -0.7375 | 0.2796 | 1.84666 / 23.88 | element 6 |
| 11 | -1.0612 | 0.8010995 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 1 | 0 | 5.4347E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first surface is plane at the center and aspheric. The patent writes it as x = E y⁴ + F y⁶.
- The printed image height is 1.1141 at the edge of the field.
- The table was read by an AI from the text of the patent and traced before it was taken.
