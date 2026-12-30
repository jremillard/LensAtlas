# Four-mirror projection system for extreme ultraviolet light, NA 0.1, 1/4x, ring radius 15 mm

- lens: US6213610B1/working-example-2
- source: US6213610B1
- example: Working Example 2 (tables 3 and 4), in text.md
- type: lithography, mirrors
- elements: 4
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.25
- numerical_aperture: 0.1
- object_field_mm: 60
- wavelength_um: 0.0134
- reading: AI

## Description

Projection system of Nikon for chip making at a wavelength of 13.4 nm. No glass lets this light
through, so there are only mirrors. Two mirrors make an intermediate image, two more make the final
one, four times smaller. A narrow arc of the mask is printed at a time while mask and wafer move.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The wavelength is 13.4 nm. There is no glass.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 421.533199 from surface 1.
- Stop: surface 1.
- Numerical aperture at the object 0.025.
- Fields, object height in mm, in y: 58, 60, 62. They lie in a ring around the axis.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 195.113908 | air | aperture stop |
| 2 | even asphere | 2430.13474 | -533.860357 | mirror | Mirror M1 |
| 3 | even asphere | 894.29705 | 851.779609 | mirror | Mirror M2 |
| 4 | sphere | infinity | 271.729305 | air | intermediate image |
| 5 | even asphere | 449.09562 | -553.918512 | mirror | Mirror M3 |
| 6 | even asphere | 651.0556 | 626.912313 | mirror | Mirror M4 |
| 7 | sphere | infinity |  |  | image |

All optical surfaces are mirrors.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -4.69482E-09 | 1.28696E-13 | -2.00847E-17 | 2.96244E-21 |
| 3 | 0 | -5.51632E-11 | -5.34445E-17 | -2.09735E-21 | 2.17365E-26 |
| 5 | 0 | 6.27931E-09 | -2.85097E-13 | 3.82388E-16 | -1.87678E-19 |
| 6 | 0 | 5.73585E-12 | 6.68044E-17 | 2.50251E-21 | -1.6808E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.25 |  | 0.001 | printed | Table 3 |
| bf | distance from mirror M4 to the image |  | 626.912313 | mm | 2.51 | printed | WD in table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Mirror system for extreme ultraviolet light. Only the ring around the axis is sharp, so rays on
  the axis say little.
- The aperture stop is the first surface. The table has two more flat rows, the stop and the
  intermediate image.
- Fields: the ring on the wafer has the radius 15 mm and a width of 1 mm. Heights at the object are
  four times as large.
- Corrected misprint: the term D (r^10) of mirror M2 is printed as -0.217365E-25. The other patent
  of this family, US6302548B1, has +0.217365E-25. With the plus sign the light of a point in the
  ring stays within 0.03 µm, with the minus sign it spreads over 5 µm. The other patent in turn has
  wrong exponents of A and B of mirror M4.
- The table was read by an AI from the text of the patent and traced before it was taken.
