# Four-group video zoom with gradient glass and grooves, 4.5-25.65 mm, example 1

- lens: US6384985B1/example-1
- source: US6384985B1
- example: Example 1
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere, diffractive
- materials: radial gradient index, model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a video camera with a zoom ratio of 5.7. It has lenses of glass whose index changes
with the distance from the axis, and one or two faces with fine grooves (diffractive surfaces) that
correct the color errors. The plane plate at the end stands for the filter. From Minolta.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for the d line (0.5876 um) in
  the first order.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 5.
- Aperture: see the table.
- Half field: see the table.
- Wavelengths: 0.5876, 0.6563 and 0.4861 um. The main one is 0.5876 um.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d6 | d8 | d10 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.5 | 1.85 | 21.8 | 1.5 | 8.956 | 0.575 | 3.151 | 0.871465 |
| 2 | 11.974 | 2.14 | 8.55 | 10.443 | 2.402 | 2.12 | 2.918 | 0.872524 |
| 3 | 25.65 | 2.65 | 4 | 16.149 | 2.401 | 3.515 | 0.5 | 0.880118 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.648 | 6 | 1.67000/57.07 |  |
| 2 | 218.761 | d2 | air | diffractive, asphere |
| 3 | 19.489 | 1.2 | gradient 1 | asphere |
| 4 | 4.584 | d4 | air | diffractive, asphere |
| 5 | -3.528 | 1.74 | 1.58913/61.11 | asphere |
| 6 | -3.632 | d6 | air |  |
| 7 | -32.736 | 2.09 | gradient 2 |  |
| 8 | -29.635 | d8 | air | asphere |
| 9 | infinity | 4.5 | 1.51633/64.15 |  |
| 10 | infinity | d10 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | 3.15946E-05 | -2.20463E-07 | 1.03431E-09 | -6.22126E-13 | 0 |
| 3 | 0 | 9.51591E-05 | 1.3971E-06 | 3.12942E-06 | -1.92338E-07 | 1.7346E-09 |
| 4 | 0 | -7.49486E-04 | 5.46413E-05 | 2.9476E-05 | -2.73638E-06 | 0 |
| 5 | 0 | -4.51936E-03 | -5.0167E-04 | 1.35049E-04 | -3.77007E-05 | -9.19654E-07 |
| 8 | 0 | -2.37059E-04 | 2.10044E-05 | -5.69272E-07 | 3.43627E-08 | -3.6109E-10 |

| gradient | wavelength (um) | N0 | N1 | N2 | N3 | N4 |
|---|---|---|---|---|---|---|
| 1 | 0.5876 | 1.68893 | 2.449E-03 | 2.5E-06 | 1.8E-07 | 6E-09 |
| 1 | 0.6563 | 1.6825 | 2.4E-03 | 1.8E-06 | 1.28E-07 | 8E-09 |
| 1 | 0.4861 | 1.70461 | 2.489E-03 | 3.6E-06 | 2.4E-07 | 4E-09 |
| 2 | 0.5876 | 1.58913 | -3.52716E-02 | -1.38879E-04 | -7.61692E-06 | 3.97344E-07 |
| 2 | 0.6563 | 1.58619 | -3.53733E-02 | -1.43585E-04 | -7.37068E-06 | 3.96329E-07 |
| 2 | 0.4861 | 1.59583 | -3.52255E-02 | -1.5668E-04 | -6.66698E-06 | 3.81394E-07 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 2 | -1.15193E-03 | -7.77674E-06 | 1.362E-07 | -7.31782E-10 | 5.90414E-13 |
| 4 | 6.50879E-03 | 3.00165E-04 | -1.51678E-05 | 1.04684E-06 | 2.33231E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5 | mm | 0.018 | printed | heading of the table |
| f_2 | focal length | position 2 | 11.974 | mm | 0.0479 | printed | heading of the table |
| f_3 | focal length | position 3 | 25.65 | mm | 0.103 | printed | heading of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- N1 of the second gradient at 656.3 nm is printed as -03.53733 x 10^-1. It is read as -0.353733 x
  10^-1.
- Stop: the text puts the aperture stop on the object side of the third lens unit, without a
  distance. So the front surface of that unit is taken.
- The table prints N3 of the first gradient at 656.3 nm as 0.128000 x 10^-8. Examples 3 and 4 have
  the same glass with 0.128000 x 10^-6, which lies in line with the other two colors, so this is
  used.
- The table was read by an AI from the text of the patent and traced before it was taken.
