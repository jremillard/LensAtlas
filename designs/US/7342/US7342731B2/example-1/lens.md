# Wafer lens with a diffractive surface for phone cameras, 2.8 mm f/2.8, example 1

- lens: US7342731B2/example-1
- source: US7342731B2
- example: Example 1, Tables 1 and 2, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.76
- f_number: 2.8
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Samsung Electro-Mechanics for phones, from the patent "Wafer scale lens and optical
system having the same". Its two lenses are made many at once by molding plastic onto plates of
glass; a diffractive surface inside the first lens corrects the color.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.56 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.5876 um in the first
  order.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.146 | 0.2 | 1.590 / 45.5 | stop, taken here, asphere |
| 2 | infinity | 0.5 | 1.474 / 65.4 |  |
| 3 | infinity | 0.05 | 1.590 / 45.5 |  |
| 4 | infinity | 0.02 | 1.440 / 54.8 | diffractive |
| 5 | 1.257 | 0.88 | air | asphere |
| 6 | 3.059 | 0.2 | 1.590 / 45.5 | asphere |
| 7 | infinity | 0.5 | 1.474 / 65.4 |  |
| 8 | infinity | 0.18 | 1.590 / 45.5 |  |
| 9 | 10.415 | 0.739 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -0.092222 | -5.4567E-03 | 3.99487E-02 | -3.21342E-02 |
| 5 | 0.586871 | 3.07686E-01 | -4.39618E-01 | 4.45806E-01 |
| 6 | -33.73643 | 8.53508E-03 | -2.23646E-02 | 9.69082E-03 |
| 9 | -779.261952 | -1.8945E-02 | -1.71877E-02 | 2.22329E-03 |

| surface | C2 | C4 | C6 | C8 | C10 | C12 |
|---|---|---|---|---|---|---|
| 4 | -0.0183372 | -0.05936 | 0.0026672 | 1.05593 | -2.15752 | 1.29605 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.76 | mm | 0.015 | printed | text |
| f2 | focal length of the second lens (surfaces 6 to 9) |  | 7.01 | mm | 0.035 | printed | text |
| ttl | distance from surface 1 to the image plane |  | 3.28 | mm | 0.012 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance to the image plane is not printed; it is calculated. With it the total length is 3.27
  as printed (3.28).
- Traced in space at f/2.8, points at 0, 10, 20 and 28 degrees are blurred over 2.4, 2.2, 2.2, 4.2
  micrometers rms. So the aspheric and the diffractive terms are right.
- The diffractive surface adds power: with it the focal length is 2.756, without it 2.958.
- The patent's formula of the phase stands only as a picture; the coefficients are taken as 2 pi /
  wavelength times the sum of a_i times r^(2 i), and the focal lengths of the text follow.
- The printed image height of 3.2 is the diagonal of the sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.
