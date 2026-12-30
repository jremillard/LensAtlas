# Zoom lens with a diffractive surface, f = 3.34 to 9.65 mm

- lens: US6101044A/embodiment-2
- source: US6101044A
- example: Embodiment 2
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.34 to 9.65
- f_number: 2.54 to 4.1
- half_field_deg: 10.9 to 29.1
- wavelength_um: 0.5876
- reading: AI

## Description

A short zoom lens by Minolta with few lenses. One surface carries fine rings that bend the light by
diffraction and so correct the colors, a job that needs extra glass otherwise.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: it adds the optical path φ(r) = C2 r² + C4 r⁴ + … in mm at the design
  wavelength of 0.5876 um, first order, so in radians 2π φ / 0.0005876. At another wavelength λ the
  path is φ λ / 0.5876. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 |
|---|---|---|---|---|---|
| 1 | 3.34 | 2.54 | 29.1 | 5.179 | 0.727 |
| 2 | 5.5 | 3.5 | 18.7 | 2.309 | 2.975 |
| 3 | 9.65 | 4.1 | 10.9 | 0.4 | 7.294 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.895 | 1.262 | 1.76743 / 49.48 | asphere |
| 2 | 3.763 | 1.304 | air | asphere |
| 3 | 5.667 | 3 | 1.83350 / 21.00 | asphere |
| 4 | 4.421 | d4 | air | asphere, diffractive |
| 5 | infinity | 0 | air | aperture stop |
| 6 | 16.38 | 3 | 1.49310 / 83.58 | asphere, diffractive |
| 7 | -2.888 | d7 | air | asphere |
| 8 | infinity | 3.6 | 1.54426 / 69.60 |  |
| 9 | infinity | 5.0343 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 7.520527E-03 | -9.5419788E-05 | -7.9108339E-06 | 0 |
| 2 | 0 | 1.1002107E-02 | 1.7890219E-03 | 1.6989267E-04 | 0 |
| 3 | 0 | -3.9449187E-03 | 7.6750573E-04 | 1.5782164E-05 | 0 |
| 4 | 0 | -9.8278411E-03 | 1.0407448E-03 | -7.6206809E-05 | 0 |
| 6 | 0 | -1.0881678E-02 | -6.6030538E-04 | -1.8087742E-04 | -6.4170689E-05 |
| 7 | 0 | 1.451109E-03 | -6.1466225E-05 | -1.0313734E-05 | 0 |

| surface | C2 | C4 |
|---|---|---|
| 4 | 7.3629437E-03 | -6.9574648E-04 |
| 6 | -5.9784243E-03 | -1.6593147E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.34 | mm | 0.0134 | printed | heading of the table |
| f_2 | focal length | position 2 | 5.5 | mm | 0.022 | printed | heading of the table |
| f_3 | focal length | position 3 | 9.65 | mm | 0.0386 | printed | heading of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- **Corrected:** the calculated image distance was 5.476373 here. The narrow beam on the axis meets at 5.0343;
  two separate calculations agree on this.
