# Zoom lens with a diffractive surface, f = 3.34 to 9.65 mm

- lens: US6101044A/embodiment-3
- source: US6101044A
- example: Embodiment 3
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.34 to 9.65
- f_number: 2.54 to 4.1
- half_field_deg: 10.55 to 28.3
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
| 1 | 3.34 | 2.54 | 28.3 | 6.358 | 4.896 |
| 2 | 5.68 | 3.1 | 17.6 | 2.723 | 7.164 |
| 3 | 9.65 | 4.1 | 10.55 | 0.588 | 11.011 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.076 | 0.8 | 1.75450 / 51.57 | asphere |
| 2 | 4.892 | 1.203 | air | asphere |
| 3 | 6.277 | 3 | 1.84666 / 23.82 | asphere |
| 4 | 4.296 | d4 | air | asphere, diffractive |
| 5 | infinity | 0.1 | air | aperture stop |
| 6 | 18.022 | 3.176 | 1.49310 / 83.58 | asphere, diffractive |
| 7 | -3.021 | d7 | air | asphere, diffractive |
| 8 | infinity | 3.6 | 1.54426 / 69.60 |  |
| 9 | infinity | 0.9979 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 1.7704213E-02 | -6.2479333E-04 | -1.5176983E-05 | 0 | 0 |
| 2 | 0 | 2.242221E-02 | 2.4218013E-03 | 3.4614924E-04 | -1.190053E-04 | 5.2834106E-06 |
| 3 | 0 | -4.6031039E-03 | 1.7477483E-03 | -2.1531297E-04 | -8.907797E-08 | 1.4228218E-06 |
| 4 | 0 | -1.2593208E-02 | 2.1442579E-03 | -4.7089638E-04 | 2.6176474E-05 | 0 |
| 6 | 0 | -1.0682211E-02 | -1.0550702E-03 | 1.4167827E-04 | -1.0157855E-04 | 0 |
| 7 | 0 | 1.180853E-03 | -2.0168018E-04 | 3.6691023E-05 | -4.0890286E-06 | 0 |

| surface | C2 | C4 |
|---|---|---|
| 4 | 5.876949E-03 | 0 |
| 6 | -1.8592257E-03 | -6.9294939E-04 |
| 7 | -1.9404985E-03 | 1.0074765E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.34 | mm | 0.0134 | printed | heading of the table |
| f_2 | focal length | position 2 | 5.68 | mm | 0.0227 | printed | heading of the table |
| f_3 | focal length | position 3 | 9.65 | mm | 0.0386 | printed | heading of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 7 has a diffractive term R4 that may be printed ten times too large: with a tenth of it
  the mean spot shrinks from 0.016 to 0.005 mm. The printed value is kept.
- The table was read by an AI from the text of the patent and traced before it was taken.
- **Corrected:** the calculated image distance was 1.328591 here. The narrow beam on the axis meets at 0.9979;
  two separate calculations agree on this.
