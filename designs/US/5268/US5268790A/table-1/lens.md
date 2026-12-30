# Tenfold zoom lens with two diffractive surfaces, f = 7.5 to 75 mm

- lens: US5268790A/table-1
- source: US5268790A
- example: Table 1, FIGS. 2 to 4
- type: zoom lens
- elements: 12
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.503 to 74.994
- wavelength_um: 0.5876
- reading: AI

## Description

A tenfold zoom lens by Hughes Aircraft for flight simulators and sensors. Flat faces of two lenses
carry rings that bend the light by diffraction. This saves glass and gives a longer zoom range in
the same space. A glass cube splits off a part of the light.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + … in mm at the design
  wavelength of 0.58756 um, first order, so in radians 2π φ / 0.00058756. At another wavelength λ
  the path is φ λ / 0.58756. A negative C2 focuses.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | Z_1 | Z_2 | Z_3 |
|---|---|---|---|---|
| 1 | 7.503 | 1.729 | 48.861 | 0.98 |
| 2 | 21.798 | 20.828 | 24.401 | 6.341 |
| 3 | 74.994 | 34.184 | 2.555 | 14.831 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.5125 | 1.4 | 1.74077 / 27.8 | SF13 |
| 2 | 43.3484 | 9.5 | 1.6516 / 58.5 | LAK7 |
| 3 | -217.721 | 0.1 | air |  |
| 4 | 41.6851 | 3.4 | 1.5168 / 64.2 | BK7 |
| 5 | 61.4151 | Z_1 | air |  |
| 6 | -900.577 | 0.9 | 1.58144 / 40.9 | LF5 |
| 7 | 19.2063 | 3.93483 | air |  |
| 8 | -17.5096 | 0.8 | 1.5168 / 64.2 | BK7 |
| 9 | infinity | Z_2 | air | diffractive |
| 10 | 661.786 | 2.9 | 1.6516 / 58.5 | LAKN7 |
| 11 | -29.0168 | 0.1 | air |  |
| 12 | 28.5963 | 5.5 | 1.6583 / 57.3 | LAK11 |
| 13 | infinity | Z_3 | air | diffractive |
| 14 | -20.6652 | 0.8 | 1.5168 / 64.2 | BK7 |
| 15 | 14.5234 | 1.2 | air |  |
| 16 | infinity | 8.3 | 1.57501 / 41.5 | LF7, beam-splitting cube |
| 17 | infinity | 8.9 | air |  |
| 18 | 659.103 | 3.9 | 1.6516 / 58.5 | LAKN7 |
| 19 | -19.2241 | 0.2 | air |  |
| 20 | 29.666 | 5.3 | 1.62041 / 60.3 | SK16 |
| 21 | -22.6192 | 1.2 | 1.80518 / 25.4 | SF6 |
| 22 | -180.939 | 22.3018 | air |  |

Materials are index / Abbe number.

| surface | C2 | C4 |
|---|---|---|
| 9 | 1.43291195E-03 | -6.1958202E-06 |
| 13 | -1.2165488556E-03 | 3.6021012116E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.503 | mm | 0.03 | printed | table below the prescription |
| f_2 | focal length | position 2 | 21.798 | mm | 0.0872 | printed | table below the prescription |
| f_3 | focal length | position 3 | 74.994 | mm | 0.3 | printed | table below the prescription |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives glass names of Schott and Ohara without numbers. The indexes are those of the
  catalogs for the d line. LAK11 is taken as 1.6583 / 57.3, the value of Schott. With them the focal
  lengths are 7.507, 21.811 and 75.055 and the image stays at 22.28 at all three positions (printed
  22.3018).
- The patent writes the diffractive surfaces as numbers of waves, f_1 = 2.43875 ρ² - 1.0545E-2 ρ⁴
  and f_2 = -2.07051 ρ² + 6.13061E-3 ρ⁴. Here they are multiplied by the wavelength 0.58756 um. The
  text says that the second one is used in the order -1. With this the focal lengths and the image
  do not fit; with +1 for both they fit to four digits. So the sign of the order is already in the
  printed formula.
- The table was read by an AI from the text of the patent and traced before it was taken.
