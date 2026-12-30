# Zoom lens for a digital camera, 13 elements, 9.16747 to 68.9613 mm, f/2.91 to 4.78

- lens: US6721105B2/example-5
- source: US6721105B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 9.16747 to 68.9613
- f_number: 2.91 to 4.78
- half_field_deg: 33.08 to 4.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon for a digital still camera with a small sensor, with five groups of positive,
negative, positive, positive and positive power. 13 elements, 1 aspheric surface.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | object distance | magnification | F-number | half field (deg) | d5 | d12 | d19 | d22 | d24 | d28 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 9.16747 | infinity | not given | 2.91 | 33.08 | 2 | 24.16348 | 7.98471 | 2.39407 | 4.59594 | 1.5033 |
| 2 | 26.97313 | infinity | not given | 3.86 | 11.71 | 17.94592 | 9.87549 | 2.81134 | 15.56902 | 4.59594 | 1.487 |
| 3 | 68.96125 | infinity | not given | 4.78 | 4.65 | 29.72195 | 2.05 | 1.24433 | 25.47698 | 4.59594 | 1.5581 |
| 4 | not given | 412.899 | -0.02099 | not given | not given | 2 | 24.16348 | 7.98471 | 2.00194 | 4.98807 | 1.5033 |
| 5 | not given | 403.256 | -0.05642 | not given | not given | 17.94592 | 9.87549 | 2.81134 | 12.70436 | 7.4606 | 1.487 |
| 6 | not given | 390.893 | -0.12211 | not given | not given | 29.72195 | 2.05 | 1.24433 | 13.24753 | 16.82539 | 1.5582 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.2443 | 1.3 | 1.846660 / 23.78 | element 1 |
| 2 | 38.0484 | 3.9497 | 1.729160 / 54.66 | element 2 |
| 3 | 741.0816 | 0.1 | air |  |
| 4 | 42.9103 | 2.6091 | 1.497000 / 81.61 | element 3 |
| 5 | 131.1686 | d5 | air |  |
| 6 | 115.4539 | 1.2 | 1.804000 / 46.58 | element 4 |
| 7 | 9.5044 | 3.8515 | air |  |
| 8 | -33.008 | 0.9 | 1.757000 / 47.82 | element 5 |
| 9 | 15.6335 | 1.9495 | 1.846660 / 23.78 | element 6 |
| 10 | 41.6939 | 0.4744 | air |  |
| 11 | 19.6682 | 2.0045 | 1.846660 / 23.78 | element 7 |
| 12 | 55.7797 | d12 | air |  |
| 13 | infinity | 0.5 | air | stop |
| 14 | 23.2401 | 2.8679 | 1.497000 / 81.61 | element 8 |
| 15 | -27.1245 | 0.7777 | air |  |
| 16 | 12.3243 | 5.5 | 1.772500 / 49.61 | element 9 |
| 17 | 31.6608 | 0.7007 | air |  |
| 18 | -47.5984 | 0.9 | 1.721510 / 29.23 | element 10 |
| 19 | 10.3567 | d19 | air |  |
| 20 | 16.9393 | 0.9 | 1.834810 / 42.72 | element 11 |
| 21 | 9.1091 | 5.7413 | 1.583130 / 59.44 | element 12 |
| 22 | -33.9323 | d22 | air | asphere |
| 23 | 21.5918 | 2.9734 | 1.487490 / 70.24 | element 13 |
| 24 | -896.4692 | d24 | air |  |
| 25 | infinity | 2.76 | 1.516330 / 64.22 | filter or cover plate |
| 26 | infinity | 2 | air |  |
| 27 | infinity | 0.5 | 1.516330 / 64.22 | filter or cover plate |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 22 | 0 | 1.8831E-05 | -1.4997E-06 | 4.8556E-08 | -7.036E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.16747 | mm | 0.0367 | printed | Table 5 in text.md |
| f_2 | focal length | position 2 | 26.97313 | mm | 0.1079 | printed | Table 5 in text.md |
| f_3 | focal length | position 3 | 68.96125 | mm | 0.2758 | printed | Table 5 in text.md |
| magnification_4 | magnification | position 4 | -0.02099 | 1 | 0.00013 | printed | Table 5 in text.md |
| magnification_5 | magnification | position 5 | -0.05642 | 1 | 0.00034 | printed | Table 5 in text.md |
| magnification_6 | magnification | position 6 | -0.12211 | 1 | 0.00073 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the radii of surfaces 15, 18 and 22 without a minus sign (27.1245, 47.5984 and
  33.9323). They are negative, as in example 3: only then do all three printed focal lengths follow,
  and the image stays at one place.
- Positions 4 to 6 are the settings for an object 500 mm from the image, focused with the fourth
  lens group. The object distance is 500 mm less the length of the lens. The printed magnifications
  follow to 4 digits.
- The patent does not print the distance of the image. The last thickness is calculated: 1.503,
  1.487, 1.558, 1.503, 1.487, 1.558 mm at the 6 positions. It stays the same, which supports the
  table.
- The F-number of the middle position is not printed.
- The half field of the middle position is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
