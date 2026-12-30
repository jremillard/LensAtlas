# Endoscope objective, 5 elements, 1 mm, f/3.438

- lens: US4674844A/embodiment-5
- source: US4674844A
- example: Embodiment 5 in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.438
- half_field_deg: 50.5
- wavelength_um: 0.5876
- reading: AI

## Description

A endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for an
endscope". It has 5 elements and 1 aspheric surface. The focal length is 1 mm at f/3.438, with a
half field of 50.5 degrees.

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
- Half field: 50.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.277 | 1.51633 / 64.15 | element 1, asphere |
| 2 | 0.7047 | 1.3918 | air |  |
| 3 | 1.8404 | 0.277 | 1.741 / 52.68 | element 2 |
| 4 | -6.2624 | 0.0554 | air |  |
| 5 | infinity | 0.0554 | air | stop |
| 6 | 3.4891 | 0.6094 | 1.62041 / 60.27 | element 3 |
| 7 | -0.554 | 0.2216 | 1.80518 / 25.43 | element 4 |
| 8 | -1.1104 | 0.9041 | air |  |
| 9 | -0.6186 | 0.277 | 1.72825 / 28.46 | element 5 |
| 10 | -1.083 | 0.3837722 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 1 | 0 | 4.6954E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first surface is plane at the center and aspheric. The patent writes it as x = E y⁴ + F y⁶.
- The printed image height is 1.1036 at the edge of the field.
- The table was read by an AI from the text of the patent and traced before it was taken.
