# Laser scanning lens, 2 elements, 316.7 mm, half field 39 degrees, embodiment 3

- lens: US5781324A/embodiment-3
- source: US5781324A
- example: Embodiment 3 in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 316.7
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: AI

## Description

A scanning lens by Ricoh for a laser printer or copier: a weak curved plastic or glass lens near the
polygon mirror and a positive lens behind it. All surfaces are spherical. The beam reaches 216 mm on
each side of the drum.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The wavelength of the index is not printed.

## System

- Object at infinity.
- Stop: 45 in front of surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 39 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -119.706 | 24.989 | 1.5721 | element 1 |
| 2 | -125.241 | 36.409 | air |  |
| 3 | -3754.779 | 24.578 | 1.71117 | element 2 |
| 4 | -236.459 | 339.5551 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 316.7 | mm | 1.27 | printed | Embodiment 3 in text.md |
| h_39deg | height of the chief ray in the plane of the paraxial focus | beam at 39 degrees to the axis | 216 | mm | 1 | printed | table of embodiment 3 in text.md |
| f_element1 | focal length of the first lens |  | 7363.8 | mm | 9 | printed | text before the table |
| f_element2 | focal length of the second lens |  | 353.8 | mm | 0.4 | printed | text before the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The stop is the facet of the polygon mirror, printed as surface 0.
- A third lens in front of the drum, with two toric faces, corrects the tilt of the mirror facets
  across the scan line. Tables 11 and 12 describe it (208 mm behind surface 4). It is not in this
  table.
- The patent names no wavelength for the indices.
- Traced focal lengths of the two lenses: 7364 and 353.8 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
