# Lens of a single-use camera, 32 mm, f/5.6, example 3

- lens: US7031080B2/example-3
- source: US7031080B2
- example: Example 3, in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 32
- f_number: 5.6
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
| 1 | 5.713 | 2.64 | 1.492/57.5 |  |
| 2 | 5.799 | 1.76 | air | asphere |
| 3 | infinity | 0.1 | air | stop |
| 4 | 127.53 | 2.25 | 1.492/57.5 |  |
| 5 | -28.32 | 25.41 | air | asphere |
| 6 | -149.33 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 1.2309 | -5.01166E-04 | 3.27578E-05 | -6.11505E-06 | 0 |
| 5 | 0 | -1.57315E-04 | 1.02189E-05 | -8.79306E-07 | 2.11327E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 32 | mm | 0.128 | printed | Example 3, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The film is curved with the radius 149.33 mm. The last thickness is the printed 25.41 mm to its
  middle.
- The focal length of the first lens is 70.39 mm in the trace; 67 mm is printed. The printed 67 mm
  does not fit the table; that of the whole lens does.
- The table was read by an AI from the text of the patent and traced before it was taken.
