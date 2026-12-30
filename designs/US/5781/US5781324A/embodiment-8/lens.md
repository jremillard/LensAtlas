# Laser scanning lens, 2 elements, 316.8 mm, half field 39 degrees, embodiment 8

- lens: US5781324A/embodiment-8
- source: US5781324A
- example: Embodiment 8 in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 316.8
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: AI

## Description

A scanning lens by Ricoh for a laser printer or copier: a weak curved plastic or glass lens near the
polygon mirror and a positive lens behind it. With 2 aspheric surfaces. The beam reaches 216 mm on
each side of the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The wavelength of the index is not printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 54.19 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 39 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -149.836 | 31.879 | 1.5721 | element 1, asphere |
| 2 | -134.57 | 33.744 | air |  |
| 3 | -10586.8 | 22.465 | 1.5721 | element 2 |
| 4 | -243.123 | 329.9883 | air | to the image, asphere |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.23852 | -8.85E-09 | 2.51E-12 | -1.63E-15 | 5.96E-20 |
| 4 | 0.33977 | -3.11E-09 | -1.89E-14 | 4E-18 | -5.45E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 316.8 | mm | 1.27 | printed | Embodiment 8 in text.md |
| h_39deg | height of the chief ray in the plane of the paraxial focus | beam at 39 degrees to the axis | 215.9 | mm | 1 | printed | table of embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the facet of the polygon mirror, printed as surface 0.
- A third lens in front of the drum, with two toric faces, corrects the tilt of the mirror facets
  across the scan line. Tables 11 and 12 describe it (198.8 mm behind surface 4). It is not in this
  table.
- The patent names no wavelength for the indices.
- Traced focal lengths of the two lenses: 1312 and 434.6 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
