# Zoom lens, 7 elements, 24 to 90 mm, f/5.7 to 9.5

- lens: US6657791B2/embodiment-3
- source: US6657791B2
- example: Numerical Embodiment 3 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24 to 90
- f_number: 5.7 to 9.5
- half_field_deg: 35.7 to 10.85
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 7 elements and 3 aspheric surfaces. The focal length is 24 to 90 mm at f/5.7 to 9.5,
with a half field of 35.7 to 10.85 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ in mm at the design
  wavelength of 587.6 nm, first order. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d6 | d7 | d13 | d15 |
|---|---|---|---|---|---|---|---|---|
| 1 | 24 | 5.7 | 35.7 | 0.4 | 2.72 | 2.49 | 9.01 | 4.794054 |
| 2 | 35.8 | not given | not given | 3.06 | 3.53 | 5.43 | 6.06 | 11.90459 |
| 3 | 90 | 9.5 | 10.85 | 11.46 | 6.49 | 10.19 | 1.31 | 40.17555 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 140.596 | 2.8 | 1.51633 / 64.2 | element 1 |
| 2 | -32.219 | 0.09 | air |  |
| 3 | -30.279 | 1 | 1.84666 / 23.8 | element 2 |
| 4 | -129.776 | d4 | air |  |
| 5 | 13.218 | 2 | 1.698947 / 30.1 | element 3 |
| 6 | 22.934 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -8.528 | 0.9 | 1.882997 / 40.8 | element 4, diffractive, asphere |
| 9 | -15.588 | 0.16 | air |  |
| 10 | 29.867 | 2.7 | 1.48749 / 70.2 | element 5 |
| 11 | -12.269 | 0.2 | air |  |
| 12 | -64.666 | 3.05 | 1.583126 / 59.4 | element 6 |
| 13 | -13.681 | d13 | air | asphere |
| 14 | -8.192 | 1.6 | 1.6779 / 55.3 | element 7, diffractive, asphere |
| 15 | -126.399 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -4.34953E-05 | 5.49157E-06 | 2.01635E-08 | 0 |
| 13 | -3.29594 | -4.9974E-05 | 4.81501E-06 | -4.43218E-08 | -1.40085E-10 |
| 14 | -0.499618 | 1.18006E-04 | 3.59909E-06 | -3.8367E-08 | 1.83805E-10 |

Diffractive terms, in mm of light path at 0.5876 µm:

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 8 | -0.00101975 | -5.88195E-05 | 4.51956E-06 |
| 14 | 0.00134487 | -8.73746E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24 | mm | 0.096 | printed | Numerical Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 35.8 | mm | 0.143 | printed | Numerical Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 90 | mm | 0.36 | printed | Numerical Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the F-number and the field only for the two ends.
- The diffractive surfaces were tested by tracing: with their C2 the three printed focal lengths
  follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
