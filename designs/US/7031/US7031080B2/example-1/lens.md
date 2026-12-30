# Lens of a single-use camera, 31.9 mm, f/5.9, example 1

- lens: US7031080B2/example-1
- source: US7031080B2
- example: Example 1, in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 31.9
- f_number: 5.9
- half_field_deg: 34.8
- wavelength_um: 0.5876
- reading: AI

## Description

A lens of two plastic elements by Fuji for a single-use film camera. The first lens is almost evenly
thick. So the focus hardly moves when its thickness is a little off, and the lens can be faster than
usual. The film is held curved.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.8 degrees.
- Image: surface 6, sphere with the radius -149.33.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.042 | 2.1 | 1.492/57.5 |  |
| 2 | 5.07 | 1.87 | air | asphere |
| 3 | infinity | 0.1 | air | stop |
| 4 | 66.41 | 1.42 | 1.492/57.5 |  |
| 5 | -35.664 | 26.34 | air | asphere |
| 6 | -149.33 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.056484 | 3.799777E-04 | 5.37644E-05 | -7.9496E-07 | 0 |
| 5 | 0 | -2.86163E-04 | 3.62122E-05 | -3.19652E-06 | 5.2393E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 31.9 | mm | 0.128 | printed | Example 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The film is curved with the radius 149.33 mm. The last thickness is the printed 26.34 mm to its
  middle.
- The focal length of the first lens is 72.11 mm in the trace; 71.93 mm is printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
