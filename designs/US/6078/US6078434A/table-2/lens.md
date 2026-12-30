# Zoom lens, 4 elements, 3.697 to 10.469 mm, f/4.1 to 5.75

- lens: US6078434A/table-2
- source: US6078434A
- example: TABLE 2 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.697 to 10.469
- f_number: 4.1 to 5.75
- half_field_deg: 25.95 to 9.75
- wavelength_um: 0.5876
- reading: AI

## Description

A very small zoom lens by Minolta for an electronic camera. Fine diffractive grooves on one surface
correct the colors, so the two groups need only one to two lenses each. A filter and a field lens
stand in front of the sensor. The focal length is 3.697 to 10.469 mm at f/4.1 to f/5.75.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ in mm at the design wavelength
  of 0.5876 um, first order. At another wavelength λ the path is φ λ / 0.5876 (λ in um). A negative
  C2 focuses.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d11 |
|---|---|---|---|---|---|---|
| 1 | 3.697 | 4.1 | 25.95 | 8.994 | 1.145 | 0.9901581 |
| 2 | 5.821 | 4.75 | 17.2 | 4.37 | 2.665 | 0.9806117 |
| 3 | 10.469 | 5.75 | 9.75 | 0.8 | 6.014 | 0.93114 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.975 | 0.4 | 1.6228 / 56.88 | element 1 |
| 2 | 2.724 | 0.97 | air |  |
| 3 | 5.378 | 1.02 | 1.84666 / 23.82 | element 2, asphere |
| 4 | 6.573 | d4 | air | asphere |
| 5 | infinity | 0.8 | air | stop |
| 6 | 2.168 | 1.971 | 1.4931 / 83.58 | element 3, asphere |
| 7 | 5.673 | d7 | air | asphere, diffractive |
| 8 | infinity | 2.5 | 1.54426 / 69.6 | filter |
| 9 | infinity | 2.5 | air |  |
| 10 | infinity | 0.7 | 1.7545 / 51.57 | element 4 |
| 11 | -47.156 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -2.3489225E-03 | -5.4585922E-04 | 4.4578691E-04 | -1.2284411E-04 | 1.0607672E-05 |
| 4 | 0 | -6.7193923E-03 | 1.0662739E-03 | -4.1692519E-04 | 4.7443644E-05 | -1.5612785E-06 |
| 6 | 0 | -2.0378356E-04 | 1.5174875E-03 | -7.6281069E-04 | 4.5957841E-04 | -1.1133638E-04 |
| 7 | 0 | 3.08329E-02 | 2.74291E-03 | 4.40522E-03 | 4.63717E-04 | 0 |

| surface | C2 | C4 |
|---|---|---|
| 7 | -0.004716803 | -0.0008920672 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.697 | mm | 0.02 | printed | TABLE 2 in text.md |
| f_2 | focal length | position 2 | 5.821 | mm | 0.02 | printed | TABLE 2 in text.md |
| f_3 | focal length | position 3 | 10.469 | mm | 0.02 | printed | TABLE 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diffractive terms R2, R4 and so on of the patent are the optical path in mm (the power of the
  grooves is -2 R2, as the patent says).
- The patent prints A12 of surface 6 as -1.1133638 x 10^-2. No picture forms with it; with 10^-4 the
  lens is sharp at all three positions. Read as -1.1133638 x 10^-4.
- The table was read by an AI from the text of the patent and traced before it was taken.
