# Zoom lens, 10 elements, 36 to 101.995 mm, f/2.56 to 5.83

- lens: US5182673A/embodiment-28
- source: US5182673A
- example: Embodiment 28 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 101.995
- f_number: 2.56 to 5.83
- half_field_deg: 32.05 to 11.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens having high variable magnification".
It has 10 elements and 2 aspheric surfaces. The focal length is 36 to 101.995 mm at f/2.56 to 5.83,
with a half field of 32.05 to 11.75 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d18 |
|---|---|---|---|---|---|
| 1 | 36 | 2.56 | 32.05 | 21.172 | 7.086776 |
| 2 | 60.6 | not given | not given | 8.391 | 16.95952 |
| 3 | 101.995 | 5.83 | 11.75 | 0.8 | 33.56934 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -60.334 | 1 | 1.835 / 42.98 | element 1 |
| 2 | 33.78 | 0.925 | air |  |
| 3 | 35.581 | 3.947 | 1.84666 / 23.83 | element 2 |
| 4 | 185.325 | d4 | air |  |
| 5 | 23.093 | 8.677 | 1.60342 / 38.01 | element 3 |
| 6 | -174.678 | 0.1 | air |  |
| 7 | 24.442 | 6.488 | 1.60562 / 43.88 | element 4, asphere |
| 8 | -32.306 | 0.8 | 1.8074 / 35.54 | element 5 |
| 9 | -235.039 | 0.321 | air |  |
| 10 | -101.312 | 1 | 1.84666 / 23.83 | element 6 |
| 11 | 16.974 | 3.759 | 1.497 / 81.61 | element 7 |
| 12 | -63.284 | 1 | air |  |
| 13 | infinity | 12.52 | air | stop |
| 14 | 124.161 | 7.988 | 1.80518 / 25.46 | element 8 |
| 15 | -12.663 | 1 | 1.883 / 40.8 | element 9 |
| 16 | -105.217 | 5.187 | air |  |
| 17 | -14.086 | 1 | 1.755 / 52.32 | element 10, asphere |
| 18 | -52.578 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.352659 | -5.95315E-06 | -2.05036E-08 | -2.90188E-11 | -2.54895E-14 |
| 17 | -0.28849 | 8.65412E-06 | 8.79603E-08 | -5.11591E-10 | 3.1711E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 28 in text.md |
| f_2 | focal length | position 2 | 60.6 | mm | 0.242 | printed | Embodiment 28 in text.md |
| f_3 | focal length | position 3 | 101.995 | mm | 0.408 | printed | Embodiment 28 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The short focal length is printed as 37.000. Used here: 36.000, as in embodiment 39 with the same
  lens.
- Embodiment 39 of the patent has the same lens elements; only the stop or the rear group moves a
  little differently.
- The table was read by an AI from the text of the patent and traced before it was taken.
