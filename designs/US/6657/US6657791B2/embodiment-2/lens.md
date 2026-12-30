# Zoom lens, 7 elements, 23.3 to 89 mm, f/5.7 to 9.2

- lens: US6657791B2/embodiment-2
- source: US6657791B2
- example: Numerical Embodiment 2 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 23.3 to 89
- f_number: 5.7 to 9.2
- half_field_deg: 36.5 to 10.95
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 7 elements and 3 aspheric surfaces. The focal length is 23.3 to 89 mm at f/5.7 to 9.2,
with a half field of 36.5 to 10.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ in mm at the design wavelength
  of 587.6 nm, first order. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d6 | d7 | d13 | d15 |
|---|---|---|---|---|---|---|---|---|
| 1 | 23.3 | 5.7 | 36.5 | 0.4 | 2.76 | 2.49 | 9.01 | 4.365445 |
| 2 | 35.3 | not given | not given | 3.15 | 3.53 | 5.44 | 6.05 | 11.46647 |
| 3 | 89 | 9.2 | 10.95 | 12.29 | 6.18 | 10.04 | 1.45 | 39.8548 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 119.032 | 2.8 | 1.48749 / 70.2 | element 1 |
| 2 | -31.228 | 0.09 | air |  |
| 3 | -29.459 | 1 | 1.84666 / 23.8 | element 2 |
| 4 | -161.019 | d4 | air |  |
| 5 | 12.767 | 2 | 1.698947 / 30.1 | element 3 |
| 6 | 23.708 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -8 | 0.9 | 1.882997 / 40.8 | element 4, diffractive, asphere |
| 9 | -14.439 | 0.16 | air |  |
| 10 | 29.867 | 2.7 | 1.48749 / 70.2 | element 5 |
| 11 | -12.269 | 0.2 | air |  |
| 12 | -78.704 | 3.05 | 1.583126 / 59.4 | element 6 |
| 13 | -13.246 | d13 | air | asphere |
| 14 | -8.391 | 1.6 | 1.74013 / 49.2 | element 7, diffractive, asphere |
| 15 | -126.075 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -5.11456E-05 | 2.49821E-06 | -1.04636E-07 | 0 |
| 13 | -3.25729 | -7.64692E-05 | 4.7638E-06 | -4.3591E-08 | -9.43351E-11 |
| 14 | -0.547159 | 1.15192E-04 | 2.87142E-06 | -3.19023E-08 | 1.34328E-10 |

Diffractive terms, in mm of light path at 0.5876 µm:

| surface | C2 | C4 |
|---|---|---|
| 8 | -0.000770584 | -3.28538E-05 |
| 14 | 0.00127153 | -7.0155E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.3 | mm | 0.0932 | printed | Numerical Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 35.3 | mm | 0.141 | printed | Numerical Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 89 | mm | 0.356 | printed | Numerical Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the F-number and the field only for the two ends.
- The diffractive surfaces were tested by tracing: with their C2 the three printed focal lengths
  follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
