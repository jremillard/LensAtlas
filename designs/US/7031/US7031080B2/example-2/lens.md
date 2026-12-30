# Lens of a single-use camera, 32 mm, f/5.6, example 2

- lens: US7031080B2/example-2
- source: US7031080B2
- example: Example 2, in text.md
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
| 1 | 5.699 | 2.65 | 1.492/57.5 |  |
| 2 | 5.775 | 1.762 | air | asphere |
| 3 | infinity | 0.1 | air | stop |
| 4 | 119.687 | 2.255 | 1.492/57.5 |  |
| 5 | -28.524 | 25.4 | air | asphere |
| 6 | -149.33 |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.529637 | -1.60337E-05 | 4.11345E-05 | -2.26599E-06 | 0 |
| 5 | 0 | -1.19867E-04 | -2.71515E-07 | 1.32466E-07 | -3.05712E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 32 | mm | 0.128 | printed | Example 2, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The film is curved with the radius 149.33 mm. The last thickness is the printed 25.4 mm to its
  middle.
- The focal length of the first lens is 70.42 mm in the trace; 70.49 mm is printed.
- The conic constant of surface 2 is printed 0.0529637. That is a misprint for 0.529637: the light
  on the axis then comes together within 0.16 wavelengths instead of 3.4.
- The table was read by an AI from the text of the patent and traced before it was taken.
