# Camera lens, 3 elements, 32.002 mm, f/4.5

- lens: US5612826A/embodiment-1
- source: US5612826A
- example: Embodiment 1, Table 1 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 32.002
- f_number: 4.5
- half_field_deg: 34.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Lens holding device for holding a lens system
and method for making". It has 3 elements and one aspheric surface. The focal length is 32.002 mm at
f/4.5, with a half field of 34.5 degrees.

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
| 1 | 9.254 | 3 | 1.78797 / 47.47 | element 1 |
| 2 | 18.356 | 1 | air |  |
| 3 | -25.662 | 1 | 1.583 / 29.9 | element 2, asphere |
| 4 | 7.857 | 1 | air |  |
| 5 | 13.542 | 2 | 1.5357 / 40.58 | element 3 |
| 6 | -15.85 | 1 | air |  |
| 7 | infinity | 25.036 | air | stop, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -5.004 | 3.91E-05 | 1.688E-09 | -5.296E-08 | 1.037E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 32.002 | mm | 0.128 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface with power |  | 26.036 | mm | 0.104 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
