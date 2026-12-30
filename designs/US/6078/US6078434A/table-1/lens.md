# Zoom lens, 3 elements, 3.6 to 7.2 mm, f/4.1 to 5.75

- lens: US6078434A/table-1
- source: US6078434A
- example: TABLE 1 in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.6 to 7.2
- f_number: 4.1 to 5.75
- half_field_deg: 26.55 to 14.05
- wavelength_um: 0.5876
- reading: AI

## Description

A very small zoom lens by Minolta for an electronic camera. Fine diffractive grooves on two surfaces
correct the colors, so the two groups need only one lens each. A filter and a field lens stand in
front of the sensor. The focal length is 3.6 to 7.2 mm at f/4.1 to f/5.75.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + C6 r⁶ + C8 r⁸ in mm at the
  design wavelength of 0.5876 um, first order. At another wavelength λ the path is φ λ / 0.5876 (λ
  in um). A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d5 | d9 |
|---|---|---|---|---|---|---|
| 1 | 3.6 | 4.1 | 26.55 | 7.803 | 0.67 | 0.48777 |
| 2 | 5.358 | 4.75 | 18.55 | 4.504 | 1.83 | 0.4880265 |
| 3 | 7.2 | 5.75 | 14.05 | 2.775 | 3.048 | 0.486145 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.656 | 0.578 | 1.7545 / 51.57 | element 1, asphere |
| 2 | 2.483 | d2 | air | asphere, diffractive |
| 3 | infinity | 0.67 | air | stop |
| 4 | 1.71 | 1.674 | 1.4931 / 83.58 | element 2 |
| 5 | 3.569 | d5 | air | asphere, diffractive |
| 6 | infinity | 2.5 | 1.54426 / 69.6 | filter |
| 7 | infinity | 2.5 | air |  |
| 8 | infinity | 0.7 | 1.7545 / 51.57 | element 3 |
| 9 | -18.706 | d9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 1.6576181E-02 | 6.0052317E-04 | 6.7063588E-04 | -1.6933671E-04 | 1.3132425E-05 |
| 2 | 0 | 1.101827E-02 | 4.7612945E-03 | 9.2668884E-04 | 6.1490051E-05 | 0 |
| 5 | 0 | 6.3412012E-02 | -3.7254376E-03 | 4.2815678E-02 | -6.745423E-03 | 0 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 2 | 0.003566111 | 0.0005583582 | 6.166221e-05 | 1.226939e-06 |
| 5 | -0.007139149 | -0.0003340277 | -0.0004503276 | -0.001356213 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.6 | mm | 0.02 | printed | TABLE 1 in text.md |
| f_2 | focal length | position 2 | 5.358 | mm | 0.02 | printed | TABLE 1 in text.md |
| f_3 | focal length | position 3 | 7.2 | mm | 0.02 | printed | TABLE 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diffractive terms R2, R4 and so on of the patent are the optical path in mm (the power of the
  grooves is -2 R2, as the patent says).
- The patent prints A4 of surface 2 as 3.1018270 x 10^-2. With it the picture is blurred at all
  three positions (spherical aberration up to 1.1 mm at f = 7.2 mm); with 1.1018270 x 10^-2 it is
  sharp at all three (0.06 mm). Read as 1.1018270 x 10^-2.
- The table was read by an AI from the text of the patent and traced before it was taken.
