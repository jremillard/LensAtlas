# Zoom lens with image stabilization, 11 elements, 1 to 9.59 mm

- lens: US5521758A/example-4
- source: US5521758A
- example: Example 4 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.59
- f_number: 1.85 to 2.65
- half_field_deg: 26.95 to 3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Variable-magnification optical system capable
of image stabilization". It has 11 elements and 2 aspheric surfaces. The focal length is 1 to 9.59
mm at f/1.85 to 2.65, with a half field of 26.95 to 3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 | d17 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 26.95 | 0.07 | 3.25 | 1.2036 | 0.8455327 |
| 2 | 3.9 | not given | not given | 2.16 | 1.16 | 0.6136 | 1.445747 |
| 3 | 9.59 | 2.65 | 3 | 3.05 | 0.27 | 1.4136 | 0.6567193 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2697 | 1.58313 / 59.4 | element 1 |
| 2 | infinity | 0.32 | air | asphere |
| 3 | 5.868 | 0.2379 | 1.80518 / 25.4 | element 2 |
| 4 | 2.992 | 1.0311 | 1.6228 / 57.1 | element 3 |
| 5 | 17.259 | 0.0317 | air |  |
| 6 | 3.917 | 0.5711 | 1.7725 / 49.6 | element 4 |
| 7 | 12.69 | 0.28 | air |  |
| 8 | infinity | d8 | air |  |
| 9 | 10.114 | 0.111 | 1.7725 / 49.6 | element 5 |
| 10 | 1.201 | 0.3855 | air |  |
| 11 | -3.051 | 0.111 | 1.6968 / 55.5 | element 6 |
| 12 | 1.587 | 0.1745 | air |  |
| 13 | 1.949 | 0.2697 | 1.84666 / 23.8 | element 7 |
| 14 | 8.539 | d14 | air |  |
| 15 | infinity | 0.1745 | air | stop |
| 16 | 2.34 | 0.4442 | 1.58313 / 59.4 | element 8, asphere |
| 17 | -9.13 | d17 | air |  |
| 18 | 2.487 | 0.0952 | 1.84666 / 23.8 | element 9 |
| 19 | 1.213 | 0.4759 | 1.51633 / 64.2 | element 10 |
| 20 | -8.578 | 0.0238 | air |  |
| 21 | 61.497 | 0.2697 | 1.60311 / 60.7 | element 11 |
| 22 | -4.232 | 0.6345 | air |  |
| 23 | infinity | 0.7931 | 1.51633 / 64.2 | plate |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.503E-04 | 0 | 0 | 0 |
| 16 | 3.307 | -5.602E-02 | -8.296E-03 | -1.426E-02 | -9.769E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 3.9 | mm | 0.0156 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 9.59 | mm | 0.047 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are given for a shortest focal length of 1.
- This lens can shift its picture against camera shake: one part of the first lens unit is tilted.
  The table is for the untilted lens.
- The aspheric coefficients of the third group are printed for surface 17, but with the radius of
  surface 16. Used here: surface 16. There the light on the axis is sharp at all positions.
- The table prints the space D17 as 1.2036 and gives the zoom values 0.89, 0.30 and 1.10 to D18,
  which is the thickness of a lens (0.0952). Used here: D17 is the variable space, with 1.2036 at
  the first position and the printed changes, so 0.3136 is added to each printed value. With that
  the three focal lengths fit within 0.5 % and the image stays in place. Treat D17 as doubtful.
- The table was read by an AI from the text of the patent and traced before it was taken.
