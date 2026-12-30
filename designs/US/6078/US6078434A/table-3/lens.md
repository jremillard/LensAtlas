# Zoom lens, 4 elements, 3.69 to 5.82 mm, f/4.1 to 4.75

- lens: US6078434A/table-3
- source: US6078434A
- example: TABLE 3 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 3.69 to 5.82
- f_number: 4.1 to 4.75
- half_field_deg: 26 to 17.2
- wavelength_um: 0.5876
- reading: AI

## Description

A very small zoom lens by Minolta for an electronic camera. Fine diffractive grooves on one surface
correct the colors, so the two groups need only one to two lenses each. A filter and a field lens
stand in front of the sensor. The focal length is 3.69 to 10.5 mm at f/4.1 to f/5.75 (the long end
is misprinted and not filed).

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d7 | d11 |
|---|---|---|---|---|---|---|
| 1 | 3.69 | 4.1 | 26 | 9.533 | 0.9 | 1.721 |
| 2 | 5.82 | 4.75 | 17.2 | 5.339 | 3.119 | 1.721 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.265 | 0.5 | 1.6228 / 56.88 | element 1, asphere |
| 2 | 16.311 | d2 | air | asphere, diffractive |
| 3 | infinity | 0.8 | air | stop |
| 4 | 2.104 | 0.971 | 1.4931 / 83.58 | element 2, asphere |
| 5 | 13.923 | 0.609 | air | asphere |
| 6 | 4.746 | 0.5 | 1.8335 / 21 | element 3, asphere |
| 7 | 2.919 | d7 | air | asphere |
| 8 | infinity | 2.5 | 1.54426 / 69.6 | filter |
| 9 | infinity | 2.5 | air |  |
| 10 | infinity | 1 | 1.7545 / 51.57 | element 4 |
| 11 | -4.342 | d11 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -8.9729161E-04 | 1.1694318E-03 | -2.0295844E-04 | 1.092601E-05 | 0 |
| 2 | 0 | -1.3032908E-03 | 1.5863549E-03 | -3.2402251E-04 | 2.060466E-05 | 0 |
| 4 | 0 | 4.8194887E-03 | -2.0974228E-04 | -4.2256435E-04 | 4.7075161E-03 | -1.1955547E-03 |
| 5 | 0 | 1.2288889E-02 | -7.6027425E-03 | 1.4017336E-02 | 6.3275903E-03 | -1.9337441E-03 |
| 6 | 0 | -1.7294753E-02 | -3.1952167E-03 | 1.2645003E-02 | 9.06209E-03 | -6.9750102E-03 |
| 7 | 0 | -9.9558593E-03 | 6.7862898E-03 | 8.9148879E-03 | 7.840857E-03 | -5.9013404E-03 |
| 11 | 0 | 8.2117902E-03 | -6.3200999E-04 | -4.179005E-05 | 1.854133E-05 | -1.369872E-06 |

| surface | C2 | C4 | C6 | C8 |
|---|---|---|---|---|
| 2 | 0.005120874 | -0.0002786369 | 7.388985e-05 | -7.433687e-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.69 | mm | 0.02 | printed | TABLE 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 1.721 | mm | 0.01 | printed | TABLE 3 in text.md |
| f_2 | focal length | position 2 | 5.82 | mm | 0.02 | printed | TABLE 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 1.721 | mm | 0.01 | printed | TABLE 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diffractive terms R2, R4 and so on of the patent are the optical path in mm (the power of the
  grooves is -2 R2, as the patent says).
- The patent prints r1 = 10.265. With r1 = -10.265 the focal lengths, the printed image distance of
  1.721 mm and the sharpness fit at two positions to 4 digits; the first group is negative, as the
  text says. The minus sign was lost.
- The long end (f = 10.500 mm, f/5.75, d2 = 2.101) is left out: the patent prints d7 = 1.719 there,
  less than at the middle position, and that gives f = 5.95 mm. About 7.99 would give both the
  printed focal length and the printed image distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
