# Zoom lens, 11 elements, 1 to 10 mm, f/1.84 to 2.65

- lens: US5933283A/example-5
- source: US5933283A
- example: Example 5 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 10
- f_number: 1.84 to 2.65
- half_field_deg: 30.8 to 3.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 11 elements and 3 aspheric
surfaces. The focal length is 1 to 10 mm at f/1.84 to 2.65, with a half field of 30.8 to 3.4
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.84 | 30.8 | 0.17 | 2.38 | 1.49 | 0.7980052 |
| 2 | 5.04 | not given | not given | 1.95 | 0.6 | 0.55 | 1.749871 |
| 3 | 10 | 2.65 | 3.4 | 2.46 | 0.1 | 1.49 | 0.8060619 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.777 | 0.17 | 1.92286 / 20.9 | element 1 |
| 2 | 4.095 | 1.1 | 1.78589 / 44.2 | element 2 |
| 3 | -18.171 | 0.04 | air |  |
| 4 | 2.902 | 0.55 | 1.77248 / 49.6 | element 3 |
| 5 | 5.902 | d5 | air |  |
| 6 | 5.507 | 0.12 | 1.88299 / 40.8 | element 4 |
| 7 | 0.928 | 0.48 | air |  |
| 8 | -1.147 | 0.12 | 1.66671 / 48.3 | element 5 |
| 9 | 1.478 | 0.42 | 1.84665 / 23.8 | element 6 |
| 10 | -10.23 | d10 | air |  |
| 11 | 1.414 | 0.61 | 1.58312 / 59.4 | element 7, asphere |
| 12 | -4.268 | 0.17 | air | asphere |
| 13 | infinity | 0.19 | air | stop |
| 14 | 1.643 | 0.12 | 1.92286 / 20.9 | element 8 |
| 15 | 1.107 | d15 | air |  |
| 16 | 1.953 | 0.54 | 1.58312 / 59.4 | element 9, asphere |
| 17 | -1.737 | 0.12 | 1.84665 / 23.8 | element 10 |
| 18 | -3.539 | 0.18 | air |  |
| 19 | infinity | 0.8 | 1.51633 / 64.2 | element 11 |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -1.563 | 1.324E-02 | -1.173E-03 | 1.018E-02 | -3.512E-03 |
| 12 | -8.513 | -1.43E-03 | 9.331E-03 | 0 | 0 |
| 16 | 0.03755 | -1.285E-02 | 7.704E-03 | -5.117E-03 | -5.486E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 5 in text.md |
| f_2 | focal length | position 2 | 5.04 | mm | 0.0202 | printed | Example 5 in text.md |
| f_3 | focal length | position 3 | 10 | mm | 0.04 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 5.0121). The
  printed focal lengths are rounded or belong to slightly other spaces.
- All lengths are in units of the shortest focal length.
- The table was read by an AI from the text of the patent and traced before it was taken.
