# Camera lens, 3 elements, 32 mm, f/4.6

- lens: US5612826A/embodiment-2
- source: US5612826A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 32
- f_number: 4.6
- half_field_deg: 34.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Lens holding device for holding a lens system
and method for making". It has 3 elements and one aspheric surface. The focal length is 32 mm at
f/4.6, with a half field of 34.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.577 | 2.5 | 1.7481 / 52.28 | element 1 |
| 2 | 18.687 | 1 | air |  |
| 3 | -23.905 | 1 | 1.5711 / 33.59 | element 2, asphere |
| 4 | 7.226 | 0.95 | air |  |
| 5 | 12.687 | 1.9 | 1.5357 / 40.58 | element 3 |
| 6 | -16.382 | 1 | air |  |
| 7 | infinity | 25.449 | air | stop, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -8.573 | 5.269E-05 | 4.169E-07 | -1.045E-07 | 2.2E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 32 | mm | 0.128 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface with power |  | 26.449 | mm | 0.106 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
