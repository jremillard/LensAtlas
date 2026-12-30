# Zoom lens with a diffractive surface, f = 3.34 to 9.65 mm

- lens: US6101044A/embodiment-1
- source: US6101044A
- example: Embodiment 1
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
| 1 | 3.34 | 2.54 | 29.1 | 6.364 | 0.938 |
| 2 | 5.5 | 3.5 | 18.7 | 2.782 | 2.976 |
| 3 | 9.65 | 4.1 | 10.9 | 0.4 | 6.892 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.233 | 0.4 | 1.76743 / 49.48 | asphere |
| 2 | 2.641 | 2.933 | air | asphere |
| 3 | 4.67 | 2.044 | 1.83350 / 21.00 | asphere |
| 4 | 3.214 | d4 | air | asphere, diffractive |
| 5 | infinity | 0.1 | air | aperture stop |
| 6 | 24.412 | 2.8 | 1.49310 / 83.58 | asphere |
| 7 | -2.98 | d7 | air | asphere, diffractive |
| 8 | infinity | 3.6 | 1.54426 / 69.60 |  |
| 9 | infinity | 5.0453 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.4096709E-03 | 7.7614229E-04 | -3.2095548E-05 | 0 |
| 2 | 0 | 4.2248094E-04 | 1.3071165E-03 | 4.4105022E-05 | 0 |
| 3 | 0 | -6.1274913E-03 | 4.0416677E-04 | 0 | 0 |
| 4 | 0 | -1.5666886E-02 | 1.4979941E-03 | -2.0274521E-04 | 0 |
| 6 | 0 | -1.183639E-02 | 7.2806595E-05 | -5.4745865E-04 | -3.6590492E-05 |
| 7 | 0 | -2.4919773E-04 | -1.7083995E-05 | -4.7574664E-05 | 0 |

| surface | C2 | C4 |
|---|---|---|
| 4 | 6.3751254E-03 | 0 |
| 7 | -3.6793989E-03 | -5.872157E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.34 | mm | 0.0134 | printed | heading of the table |
| f_2 | focal length | position 2 | 5.5 | mm | 0.022 | printed | heading of the table |
| f_3 | focal length | position 3 | 9.65 | mm | 0.0386 | printed | heading of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table gives A4 of surface 7 as +0.24919773E-3. With the minus sign the mean spot over field
  and zoom shrinks from 0.038 to 0.006 mm, so the minus sign is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
- **Corrected:** the calculated image distance was 5.382796 here. The narrow beam on the axis meets at 5.0453;
  two separate calculations agree on this.
