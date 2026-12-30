# Zoom lens, 4 elements, 31.875 to 48.75 mm, f/7.8 to 9.5

- lens: US5835287A/embodiment-6
- source: US5835287A
- example: Embodiment 6 (table 6) in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 31.875 to 48.75
- f_number: 7.8 to 9.5
- half_field_deg: 35.715 to 23.77
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 4
elements and 2 aspheric surfaces. The focal length is 31.875 to 48.75 mm at f/7.8 to 9.5, with a
half field of 35.715 to 23.77 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d5 | d6 | d10 |
|---|---|---|---|---|---|---|---|
| 1 | 31.875 | 7.8 | 35.715 | 13.866 | 1.25 | 13.407 | 31.107 |
| 2 | 41.25 | 8.6 | 27.885 | 6.282 | 8.834 | 6.406 | 37.919 |
| 3 | 48.75 | 9.5 | 23.77 | 2.235 | 12.881 | 0.625 | 43.513 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 124.839 | 1.5 | 1.65844 / 50.84 | element 1 |
| 2 | 20.8333 | 7.5 | air |  |
| 3 | infinity | d3 | air |  |
| 4 | 17.259 | 2.5 | 1.49108 / 57.57 | element 2, asphere |
| 5 | 75.0479 | d5 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | 17.4813 | 3.214 | 1.48749 / 70.45 | element 3 |
| 8 | -105.3704 | 5.281 | air |  |
| 9 | -73.0714 | 1.625 | 1.58518 / 30.24 | element 4, asphere |
| 10 | 41.5076 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -9.25747E-06 | -1.69397E-07 | 1.84503E-09 | -6.20878E-12 |
| 9 | 0 | -9.10285E-05 | 4.0226E-07 | -1.2331E-08 | 8.83985E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 31.875 | mm | 0.128 | printed | Embodiment 6 (table 6) in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 31.107 | mm | 0.19125 | printed | Embodiment 6 (table 6) in text.md |
| f_2 | focal length | position 2 | 41.25 | mm | 0.165 | printed | Embodiment 6 (table 6) in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 37.919 | mm | 0.2475 | printed | Embodiment 6 (table 6) in text.md |
| f_3 | focal length | position 3 | 48.75 | mm | 0.195 | printed | Embodiment 6 (table 6) in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 43.513 | mm | 0.2925 | printed | Embodiment 6 (table 6) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints -124.8390 for the radius of surface 1. It is +124.839: the text calls the first
  lens a negative meniscus that is convex to the object, and the printed focal lengths follow only
  so.
- The patent prints 41.0714 for the radius of surface 10. That does not give the printed focal
  lengths of lens L4 (-45.000) and of the third group (64.104). The value 41.5076 was calculated
  from the first of them. The second, all three focal lengths and all three image distances then
  follow to 4 or 5 digits.
- The patent prints d3 as 2.35 for the longest focal length. A digit is lost, it is 2.235: the
  second group and the fixed stop then keep their distance (d3 + d5 = 15.116), as at the two other
  focal lengths.
- The table was read by an AI from the text of the patent and traced before it was taken.
