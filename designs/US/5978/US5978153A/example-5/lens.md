# Zoom lens, 14 elements, 100.03 to 293.5 mm, f/5.7

- lens: US5978153A/example-5
- source: US5978153A
- example: Numerical Example 5 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 100.03 to 293.5
- f_number: 5.7
- half_field_deg: 12.2 to 4.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens with diffractive optical elements".
It has 14 elements and diffractive surfaces. The focal length is 100.03 to 293.5 mm at f/5.7,
with a half field of 12.2 to 4.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ in mm at the d
  line (587.6 nm), first order, so in radians 2π φ / 0.0005876. At another wavelength λ the path is
  φ λ / 587.6 nm. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus,
  with the diffractive surfaces.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 100.03 | 5.7 | 12.2 | 9.18 | 36.55 | 27.47 | 81.725 |
| 2 | 210.4 | not given | not given | 55.12 | 15.77 | 2.32 | 81.705 |
| 3 | 293.5 | 5.7 | 4.2 | 66.6 | 0.33 | 6.27 | 81.719 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 146.261 | 3 | 1.805177 / 25.4 | element 1 |
| 2 | 85.187 | 7 | 1.58913 / 61.2 | element 2 |
| 3 | 16103.45 | 0.2 | air | diffractive |
| 4 | 116.055 | 5 | 1.51633 / 64.2 | element 3 |
| 5 | 1171.861 | d5 | air |  |
| 6 | 7637.252 | 1.5 | 1.696797 / 55.5 | element 4, diffractive |
| 7 | 44.705 | 4 | air |  |
| 8 | -48.564 | 1.5 | 1.696797 / 55.5 | element 5 |
| 9 | 48.707 | 3.6 | 1.805177 / 25.4 | element 6 |
| 10 | -294.937 | d10 | air |  |
| 11 | 117.8 | 5.7 | 1.531717 / 48.9 | element 7 |
| 12 | -33.41 | 2.4 | 1.805177 / 25.4 | element 8 |
| 13 | -58.876 | d13 | air |  |
| 14 | infinity | 2 | air | stop |
| 15 | 36.267 | 4 | 1.613749 / 56.4 | element 9 |
| 16 | 66.735 | 1.1 | air |  |
| 17 | 58.823 | 2.5 | 1.805177 / 25.4 | element 10 |
| 18 | 29.038 | 4 | 1.592701 / 35.3 | element 11 |
| 19 | 77.581 | 12.8 | air |  |
| 20 | infinity | 21.78 | air |  |
| 21 | 295.201 | 3.5 | 1.603112 / 60.7 | element 12 |
| 22 | -76.406 | 3.55 | air |  |
| 23 | -31.505 | 1.5 | 1.772499 / 49.6 | element 13 |
| 24 | -270.608 | 3.9 | 1.647689 / 33.8 | element 14 |
| 25 | -63.977 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 3 | -1.4071E-05 | -3.63575E-09 | 1.89207E-12 | -1.7067E-15 |
| 6 | -9.44142E-05 | 5.37259E-08 | -6.33318E-10 | 1.59824E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 100.03 | mm | 0.4 | printed | Numerical Example 5 in text.md |
| f_2 | focal length | position 2 | 210.4 | mm | 0.842 | printed | Numerical Example 5 in text.md |
| f_3 | focal length | position 3 | 293.5 | mm | 1.17 | printed | Numerical Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal lengths follow from the table only together with the diffractive surfaces.
- Surface 20 is a second, fixed stop.
- The table was read by an AI from the text of the patent and traced before it was taken.
