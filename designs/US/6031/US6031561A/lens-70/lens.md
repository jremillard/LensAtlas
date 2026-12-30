# Scanning lens, 4 elements, 426.4 mm

- lens: US6031561A/lens-70
- source: US6031561A
- example: Lens 70 in text.md
- type: scanning lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 426.4
- half_field_deg: 27
- wavelength_um: 0.532
- reading: AI

## Description

A scanning lens by Eastman Kodak Company from the patent "Printer system having a plurality of light
sources of different wavelengths". It has 4 elements with spherical surfaces only. The focal length
is 426.4 mm, with a half field of 27 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The indices are printed with three decimals, for the green laser line at 532 nm.

## System

- Object at a distance of -995.7 from surface 1.
- Stop: 24 in front of surface 1, as printed in the patent. The facet of the polygon mirror stands
  there.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 27 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -33.0678 | 10.634 | 1.529 / 77 | element 1 |
| 2 | -44.642 | 0.925 | air |  |
| 3 | -341.05 | 7.654 | 1.641 / 60.1 | element 2 |
| 4 | -85.6131 | 0.836 | air |  |
| 5 | 423.736 | 12.55 | 1.785 / 26.1 | element 3 |
| 6 | 129.48 | 6.034 | air |  |
| 7 | 139.081 | 19.689 | 1.62 / 36.4 | element 4 |
| 8 | 403.727 | 315.5243 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 426.4 | mm | 1.71 | printed | Lens 70 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- F-theta lens of a printer with lasers of 458, 532 and 685 nm. The light comes from a polygon
  mirror. Along the line it converges to a point 488.9 mm behind the focus of the lens; the object
  distance of -995.7 is calculated from this number.
- A concave cylindrical mirror (radius 190.5, 153.053 mm behind the last vertex, tilted by 7
  degrees) images the facet of the polygon across the line. It is not in the table here. The surface
  to be printed is 162.96 mm behind it, together 316.0 mm behind the last vertex, and there the
  light of the lens comes to its focus.
- Traced heights at 316.0 mm behind the last vertex for 9, 18 and 27 degrees: 50.2, 101.5 and 155.2
  mm. Table 1B prints 50.1, 101.3 to 101.5 and 154.6 for a turning polygon, whose facet also moves
  along the axis.
- US6064417A and US5838355A print the same lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
