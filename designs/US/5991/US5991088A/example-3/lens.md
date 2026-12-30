# Illumination lens of a lithography machine with an aspheric plate, 190.026 mm

- lens: US5991088A/example-3
- source: US5991088A
- example: Numerical Example 3 in text.md
- type: lithography, illumination
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 190.026
- wavelength_um: 0.2482
- reading: AI

## Description

A lens of Canon that lights the mask of a lithography machine at 248 nm evenly. A flat plate with an
aspheric face can be moved to change the evenness without moving anything else.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The material column gives the index of fused silica at 248.2 nm.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 90.
- Field: image heights up to 28.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 83.1 | air | stop |
| 2 | 97.613 | 8 | 1.508456 | element 1 |
| 3 | 76 | 13.66 | air |  |
| 4 | 103 | 23 | 1.508456 | element 2 |
| 5 | 785.867 | 0.5 | air |  |
| 6 | 114.768 | 8 | 1.508456 | element 3 |
| 7 | 119.135 | 146.49 | air |  |
| 8 | 174.495 | 39.5 | 1.508456 | element 4 |
| 9 | -172.705 | 25.2 | air |  |
| 10 | infinity | 8 | 1.508456 | element 5 |
| 11 | infinity | 5.3 | air | asphere |
| 12 | -4968.018 | 7 | 1.508456 | element 6 |
| 13 | 407.594 | 15.4 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 2.13327E-07 | -7.47283E-12 | -8.31892E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 190.026 | mm | 0.76 | printed | Numerical Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light source image stands at the stop in front of the lens, and the lens spreads its light
  evenly over a circle of 57 mm diameter. Real lithography machines have the masking blades there.
- The last thickness is the printed distance to the lit surface. The paraxial focus lies 14.79 mm
  behind the last lens.
- The patent moves the plates with the aspheric or diffractive face (positions A and B) to make the
  edge of the lit circle brighter or darker. The text gives only one set of distances; the other is
  missing in it.
- The table was read by an AI from the text of the patent and traced before it was taken.
