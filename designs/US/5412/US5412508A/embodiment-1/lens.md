# Zoom lens, 5 elements, 36 to 66.7 mm, f/5.5 to 7.4

- lens: US5412508A/embodiment-1
- source: US5412508A
- example: Preferred Embodiment 1 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 66.7
- f_number: 5.5 to 7.4
- half_field_deg: 30.83
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Industrial Technology Research Institute from the patent "Compact zoom lens system".
It has 5 elements and 2 aspheric surfaces. The focal length is 36 to 66.7 mm at f/5.5 to 7.4, with a
half field of 30.83 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 6. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d10 | half field (deg) |
|---|---|---|---|---|---|
| 1 | 36 | 5.5 | 13.0654 | 10.20359 | 30.83 |
| 2 | 51 | not given | 6.9978 | 25.95616 | not given |
| 3 | 66.7 | 7.4 | 3.8013 | 41.22465 | not given |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.6948 | 2.3661 | 1.754 / 27.6 | element 1 |
| 2 | -33.6339 | 0 | air |  |
| 3 | 10.3686 | 2.2313 | 1.508 / 59.4 | element 2 |
| 4 | 14.0592 | 1.8556 | air |  |
| 5 | 34.54439 | 2.6462 | 1.491 / 57.1 | element 3, asphere |
| 6 | -15.0073 | d6 | air |  |
| 7 | -62.423 | 3 | 1.491 / 57.1 | element 4 |
| 8 | -23.39927 | 4.6983 | air | asphere |
| 9 | -11.5845 | 1 | 1.636 / 57.1 | element 5 |
| 10 | -267.0023 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -29.895477 | -7.9568E-05 | -3.47716E-06 | 1.18798E-07 | -3.03034E-09 |
| 8 | 3.36662 | -8.55497E-06 | -6.66297E-11 | -2.41659E-09 | 1.27578E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.42 | printed | Preferred Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 51 | mm | 1 | printed | Preferred Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 66.7 | mm | 0.267 | printed | Preferred Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 6 as the stop is a choice, not from the patent: with it the picture is sharp up to the
  edge, with the first surface as the stop it is not.
- The text repeats the half field of 30.83 degrees for all three positions. It fits 36 mm and the 35
  mm film only, so it is entered for the first position.
- The patent prints no image distance.
- The table prints the radius of S8 as 23.39927. The table of the aspheric terms gives its curvature
  as -0.04273638, that is -23.39927; without the minus sign no focal length comes out. -23.39927 is
  used.
- The focal lengths follow only within 1 to 2 % (36.37, 51.88 and 66.91 mm); the indices are printed
  with three decimals.
- At 66.7 mm and f/7.4 the rays at the very edge of the beam do not reach the common focus (surface
  5); the printed aspheric terms are kept.
- The table was read by an AI from the text of the patent and traced before it was taken.
