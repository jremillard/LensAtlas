# Zoom lens, 7 elements, 23 to 87 mm, f/5.7 to 9.2

- lens: US6657791B2/embodiment-1
- source: US6657791B2
- example: Numerical Embodiment 1 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 23 to 87
- f_number: 5.7 to 9.2
- half_field_deg: 36.9 to 11.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 7 elements and 2 aspheric surfaces. The focal length is 23 to 87 mm at f/5.7 to 9.2,
with a half field of 36.9 to 11.2 degrees. The table gives 3 positions.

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
| 1 | 23 | 5.7 | 36.9 | 0.86 | 2.48 | 2.49 | 8.98 | 4.559372 |
| 2 | 34.5 | not given | not given | 3.45 | 3.16 | 5.31 | 6.16 | 11.68209 |
| 3 | 87 | 9.2 | 11.2 | 10.22 | 6.31 | 9.71 | 1.76 | 40.24051 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 111.683 | 2.8 | 1.48749 / 70.2 | element 1 |
| 2 | -31.484 | 0.1 | air |  |
| 3 | -29.459 | 1 | 1.84666 / 23.8 | element 2 |
| 4 | -161.019 | d4 | air |  |
| 5 | 13.051 | 2 | 1.698947 / 30.1 | element 3 |
| 6 | 23.437 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -8.396 | 0.9 | 1.882997 / 40.8 | element 4 |
| 9 | -13.628 | 0.18 | air |  |
| 10 | 38.975 | 2.7 | 1.48749 / 70.2 | element 5 |
| 11 | -14.738 | 0.2 | air |  |
| 12 | -87.008 | 3.05 | 1.583126 / 59.4 | element 6 |
| 13 | -12.394 | d13 | air | diffractive, asphere |
| 14 | -8.534 | 1.6 | 1.74013 / 49.2 | element 7, diffractive, asphere |
| 15 | -118.05 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -2.64412 | -3.37097E-05 | 3.51536E-06 | -3.99235E-08 | 3.54098E-11 |
| 14 | -0.5343 | 1.30765E-04 | 2.02729E-06 | -2.44765E-08 | 1.07089E-10 |

Diffractive terms, in mm of light path at 0.5876 µm:

| surface | C2 | C4 |
|---|---|---|
| 13 | -0.000999565 | -2.68057E-05 |
| 14 | 0.0017891 | 6.37795E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23 | mm | 0.092 | printed | Numerical Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 34.5 | mm | 0.138 | printed | Numerical Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 87 | mm | 0.348 | printed | Numerical Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- K of surface 14 is printed as -8.5343. Used here: -0.5343, one digit changed; the other
  embodiments have -0.55 and -0.50. With it the light at 87 mm falls within 0.03 mm on the axis and
  0.22 mm at the edge of the picture; with -0.85343 it is 0.07 and 0.9 mm, with the printed value
  nothing is sharp. With a minus sign for C4 of the same surface, as in the other three embodiments,
  it would be sharper still (0.01 and 0.07 mm); the printed sign is kept.
- The patent prints the F-number and the field only for the two ends.
- The diffractive surfaces were tested by tracing: with their C2 the three printed focal lengths
  follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
