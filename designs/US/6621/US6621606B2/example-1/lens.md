# Eyepiece with a hologram for a head-worn display, 30 x 22.7 degrees, f = 21.2 mm

- lens: US6621606B2/example-1
- source: US6621606B2
- example: Example 1, in text.md
- type: headset eyepiece
- elements: 2
- surfaces: sphere, anamorphic asphere, freeform XY polynomial, diffractive, mirror, tilted and decentered
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 21.2
- half_field_deg: 18.5
- wavelength_um: 0.63
- reading: AI

## Description

A small display worn on the head, by Olympus, with a hologram as one of its mirrors. The light
from the eye goes through a first plastic prism and a thin hologram on the cement face into a
second prism. A curved mirror on its back sends it to the hologram, which now reflects it, because
the light meets it at another angle, and bends it a little like a lens. Then it leaves the prism
below and reaches the display. The hologram has three layers, for red, green and blue. The table
runs backwards, from the eye to the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along the z axis of the surface, measured to the
  foot of the next one. The axes do not turn around at a mirror, so after a mirror the light runs
  against z and thicknesses can have both signs. The material after a mirror is the one before it.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y. Its thickness follows the new z axis.
- The patent gives the place of each surface as X, Y, Z and three angles, from the origin of the
  system or from a reference plane. The shifts, tilts and distances here were calculated from
  these numbers.
- XY polynomial: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of the coefficients times x^m y^n,
  with c = 1/radius. The patent numbers the coefficients C_j, with j = ((m+n)² + m + 3n)/2 + 1.
- Anamorphic asphere: z = (cx x² + cy y²) / (1 + sqrt(1 - (1+Kx) cx² x² - (1+Ky) cy² y²)) + AR
  ((1-AP) x² + (1+AP) y²)² + BR ((1-BP) x² + (1+BP) y²)³ + CR ((1-CP) x² + (1+CP) y²)⁴ + DR
  ((1-DP) x² + (1+DP) y²)⁵, with cx and cy one over the radii.
- Diffractive surface: it adds the light path in mm that its table gives, the sum of the numbers
  times x^m y^n, in the first order at 630 nm. At another wavelength λ the path is that times λ /
  630 nm. This is the red layer of the hologram. The green layer (525 nm) and the blue one (470
  nm) give the same path times their wavelength over 630 nm.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are at the d line (587.56 nm), as printed. The patent prints no index for
  630 nm.

## System

- Object at a distance of 1000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter 4.
- Fields, field angle in deg as (x, y): (0, 0), (0, 11.35), (0, -11.35), (15, 0), (15, 11.35),
  (15, -11.35).
- Wavelengths: 0.63 um. The main one is 0.63 um.
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 28.15 | air | stop, surface 1 in the patent |
| 2 | coordinate break |  | 0 |  |  |
| 3 | XY polynomial | infinity | 3.9833599 | 1.5254 / 56.2 | surface 2 in the patent |
| 4 | coordinate break |  | 0 |  |  |
| 5 | anamorphic asphere | y: infinity, x: -128.44 | 6.0336005 | 1.5254 / 56.2 | cement face, light passes, surface 3 in the patent |
| 6 | coordinate break |  | 0 |  |  |
| 7 | XY polynomial | infinity | -8.297839 | mirror | mirror inside the prism, surface 4 in the patent |
| 8 | coordinate break |  | 0 |  |  |
| 9 | anamorphic asphere | y: infinity, x: -128.44 | 7.9584646 | mirror | mirror inside the prism, hologram on the cement face, reflects, diffractive, surface 5 in the patent |
| 10 | coordinate break |  | 0 |  |  |
| 11 | XY polynomial | infinity | 6.111519 | air | surface 6 in the patent |
| 12 | coordinate break |  | 0 |  |  |
| 13 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | Kx | Ky | AR | BR | CR | DR | AP | BP | CP | DP |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

| term | surface 3 | surface 7 | surface 11 |
|---|---|---|---|
| K | 0 | 0 | 0 |
| x^2 y^0 | 0.0064041 | -0.0086139 | 0.0010827 |
| x^0 y^2 | 0.024142 | -0.0020278 | -0.023537 |
| x^2 y^1 | -7.255500E-05 | 1.977400E-05 | -5.311700E-04 |
| x^0 y^3 | 2.780100E-04 | 2.887600E-05 | -9.144300E-04 |
| x^4 y^0 | 4.941800E-06 | 6.129800E-07 | -3.602900E-05 |
| x^2 y^2 | 4.554400E-06 | -4.213600E-07 | 3.346600E-04 |
| x^0 y^4 | 9.438400E-06 | 3.607300E-06 | 1.761100E-04 |
| x^4 y^1 | -5.757900E-07 | -1.462400E-07 | 3.550400E-06 |
| x^2 y^3 | 1.141600E-06 | 3.654800E-07 | -1.999500E-05 |
| x^0 y^5 | 3.126500E-07 | 2.725300E-07 | -7.110000E-06 |

Diffractive terms of surface 9, in mm of light path at 0.63 µm:

| term | surface 9 |
|---|---|
| x^0 y^1 | 0.0047061 |
| x^2 y^0 | -7.103600E-04 |
| x^0 y^2 | -7.153900E-04 |
| x^2 y^1 | -4.142400E-05 |
| x^0 y^3 | -1.063600E-05 |
| x^4 y^0 | -5.188200E-06 |
| x^2 y^2 | -8.238800E-07 |
| x^0 y^4 | 2.370500E-07 |
| x^4 y^1 | -2.289600E-08 |
| x^2 y^3 | 9.349800E-09 |
| x^0 y^5 | -9.785200E-08 |
| x^6 y^0 | 2.651000E-08 |
| x^4 y^2 | 5.254800E-09 |
| x^2 y^4 | -5.871000E-10 |
| x^0 y^6 | -3.795900E-09 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 2 | 0 | -0.96 | -10.11 | 0 | 0 | decenter first |
| 4 | 0 | 4.3381268 | -9.98 | 0 | 0 | decenter first |
| 6 | 0 | -5.8909562 | 34.06 | 0 | 0 | decenter first |
| 8 | 0 | 1.5011888 | -34.06 | 0 | 0 | decenter first |
| 10 | 0 | 7.8435477 | -48.86 | 0 | 0 | decenter first |
| 12 | 0 | 2.1056676 | -179.76 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| hologram_y_1 | y where the ray meets the hologram | ray from the middle of the eye, field (0, 0) | 1.357 | mm | 0.05 | printed | Hologram data for red, ray 1 |
| hologram_y_2 | y where the ray meets the hologram | ray from the middle of the eye, field (0, -11.35) | -8.268 | mm | 0.05 | printed | Hologram data for red, ray 2 |
| hologram_x_3 | x where the ray meets the hologram, sign left out | ray from the middle of the eye, field (15, -11.35) | 8.319 | mm | 0.05 | printed | Hologram data for red, ray 3 |
| hologram_y_3 | y where the ray meets the hologram | ray from the middle of the eye, field (15, -11.35) | -8.478 | mm | 0.05 | printed | Hologram data for red, ray 3 |
| hologram_x_4 | x where the ray meets the hologram, sign left out | ray from the middle of the eye, field (15, 0) | 7.533 | mm | 0.05 | printed | Hologram data for red, ray 4 |
| hologram_y_4 | y where the ray meets the hologram | ray from the middle of the eye, field (15, 0) | 1.159 | mm | 0.05 | printed | Hologram data for red, ray 4 |
| hologram_x_5 | x where the ray meets the hologram, sign left out | ray from the middle of the eye, field (15, 11.35) | 6.822 | mm | 0.05 | printed | Hologram data for red, ray 5 |
| hologram_y_5 | y where the ray meets the hologram | ray from the middle of the eye, field (15, 11.35) | 9.892 | mm | 0.05 | printed | Hologram data for red, ray 5 |
| hologram_y_6 | y where the ray meets the hologram | ray from the middle of the eye, field (0, 11.35) | 10.418 | mm | 0.05 | printed | Hologram data for red, ray 6 |
| image_x | x of the picture at the edge, sign left out | field (15, 0) | 5.632 | mm | 0.05 | printed | half of the display, 11.264 mm |
| image_y | height of the picture from its middle | field (0, 11.35) | 4.224 | mm | 0.1 | printed | half of the display, 8.448 mm |

## Printed but not compared

- The angles at the hologram, the fringe spacing and the same data for green and blue: see
  text.md. In the direction y the angles come out within about 0.6 degrees; in x the patent does
  not say how they are measured.
- Lateral aberrations and distortion: only as curves in figures.

## Notes

- Focal length from the table: 21.75 mm in x and 20.78 mm in y; the patent says 21.2 mm.
- A beam 4 mm wide meets at the display within 0.10 to 0.14 mm (rms diameter).
- Misprint corrected: C6 (y²) of the first face is printed as 2.4142E-3, taken as 2.4142E-2. With
  it the six printed places on the hologram come out within 0.05 mm, the light becomes sharp and
  both picture sizes fit. As printed the places are off by up to 4.5 mm.
- The hologram numbers H are used as printed: H2 y, H3 x², H5 y², H7 x² y, H9 y³ and so on, a
  light path in mm. The start points of the hologram are both "real" and at (0, 0, 0), so they add
  nothing.
- The cement face is a cylinder, curved in x only. It is used twice: the light first passes it,
  then the hologram on it reflects it.
- The picture is 1000 mm away (-1 dioptre), as in the first row of the table.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
