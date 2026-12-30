# Laser scanning lens with one aspheric element, 137 mm

- lens: US6462853B2/optical-system-a
- source: US6462853B2
- example: Optical system A, text.md
- type: laser scanning lens
- elements: 1
- surfaces: toroid
- materials: refractive index
- configurations: 1
- object: infinity
- focal_length_mm: not given
- half_field_deg: not given
- wavelength_um: not given
- reading: AI

## Description

An f-theta lens for laser printers and copiers, by Ricoh: a single lens between the turning mirror
and the drum. The patent is about two slanted glass plates that seal the mirror and the housing.
They keep reflected light away and straighten the scan line.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along the axis.
- y runs along the scan line, x across it.
- Toroid: along the scan line z = c y² / (1 + sqrt(1 - (1+K) c² y²)) + sum of A_n y^n, where c = 1 /
  radius y. K is the usual conic constant (0 is a sphere). At each y the curve across it is a circle
  in a plane parallel to the xz plane (text: "in a plane perpendicular to the deflection
  directions"). Its radius is Rs(y) = radius x + sum of B_n y^n.

## System

- Object at infinity.
- Stop: 33.1 in front of surface 1.
- Entrance pupil diameter: not given. Use 5. No expected value depends on it.
- Field: not given.
- Wavelengths: not given. Use 0.78 um. The index is that of the patent.
- Image: surface 3, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | toroid | y: 160.3, x: -108.6 | 13.5 | 1.5193 | asphere, radius in x changes along y |
| 2 | toroid | y: -139.3, x: -15.2 | 128.6 | air | asphere, radius in x changes along y |
| 3 | sphere | infinity |  |  | image, the drum of the printer |

Materials are refractive indices.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -58.38 | -9.23E-07 | 3.66E-10 | -8.34E-14 | 1.11E-17 |
| 2 | 4.83 | -9.71E-07 | 2.37E-10 | -8.06E-14 | 2.65E-17 |

Change of the radius across the scan line:

| surface | B2 | B4 | B6 | B8 | B10 | B12 |
|---|---|---|---|---|---|---|
| 1 | 0.078 | -3.15E-04 | 8.17E-07 | -1.1E-09 | 7.35E-13 | -1.88E-16 |
| 2 | -0.00169 | 3.42E-06 | -4.29E-09 | 5.63E-12 | -4.19E-15 | 1.3E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| beta | lateral magnification across the scan line (x) between the turning mirror and the image plane, size without its sign |  | 2.9 |  | 0.05 | printed | text.md, table of the embodiments 1 to 4: |β| |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the turning mirror (polygon). Along y the beam that comes from it is parallel; across
  the scan line the light comes from a line on the mirror.
- Left out: the glass plate of 1.9 mm between mirror and lens (16 mm from the mirror, slanted) and
  the one of 1.9 to 3 mm behind the lens (79.5 mm from it). Their index is not printed, and the
  slant differs in the embodiments 1 to 4.
- Ray trace: |β| is 2.92 on the axis. The light meets the drum at 23.79, 47.67, 71.63 and 107.55 mm
  for 10, 20, 30 and 45 degrees, 136.7 mm times the angle within 0.4 %.
- Along the scan line a parallel beam is sharp 13 mm behind the drum in the middle and 8 mm at 45
  degrees. The text calls the beam "approximately parallel, for example"; if it runs together a
  little (to a point about 2 m ahead), it is sharp within about 3 mm of the drum.
- Across the scan line the focus lies 5 mm behind the drum in the middle and 9 mm in front of it at
  45 degrees. A shift of the mirror face by 1 mm, as it happens when the polygon turns, moves it by
  8.5 mm; the patent does not print the size of the polygon.
- The table was read by an AI from the text of the patent and traced before it was taken.
