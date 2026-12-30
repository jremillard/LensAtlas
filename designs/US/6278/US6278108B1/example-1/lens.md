# Cylinder lens for the start sensor of a laser scanner, 21.66 mm

- lens: US6278108B1/example-1
- source: US6278108B1
- example: Example 1, table 1, in text.md
- type: laser scanning lens, sensor
- elements: 1
- surfaces: toroid or cylinder
- materials: index and Abbe number
- configurations: 1
- object: finite
- focal_length_mm: 21.66
- wavelength_um: 0.58756
- reading: AI

## Description

A small plastic cylinder lens in front of the light sensor that tells a laser printer where a scan
line starts. It gathers the light across the scan line only. The sensor stands on purpose not in
its focus: the spot is then a line, so the sensor still sees it when the beam lies a little too
high or too low. By Fuji Photo Optical.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along z. After a mirror the light runs against z,
  so thicknesses are negative until the next mirror.
- A coordinate break moves and turns the axes for everything after it: first by the decenters,
  then about x, then about the new y, then about the new z ("tilts first": the reverse). A
  positive tilt about x turns the z axis towards -y, about y towards +x.
- The table holds the section across the scan line, the plane x, z. The two scanning lenses are
  cylinders that work only along the scan line; the patent gives them as flat here and does not
  print their radii along the scan line.
- The path is unfolded: the mirror between surface 5 and 6 is left out.

## System

- Object at a distance of 16.65 from surface 1. It is the point where the light leaves the turning
  mirror.
- Stop: not given. Use surface 5. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 12.92 | 1.72825 / 28.3 | scanning lens 1, flat across the scan line |
| 2 | sphere | infinity | 26.82 | air |  |
| 3 | sphere | infinity | 14.76 | 1.72825 / 28.3 | scanning lens 2, flat across the scan line |
| 4 | sphere | infinity | 249.3 | air |  |
| 5 | toroid | y: infinity, x: 10.5 | 5 | 1.49023 / 57.5 | cylinder lens |
| 6 | toroid | y: infinity, x: infinity | 14.5 | air |  |
| 7 | sphere | infinity |  |  | image, the sensor |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length | surfaces 5 and 6, across the scan line (x) | 21.66 | mm | 0.26 | printed | table 1 |
| image | paraxial image from surface 6 | across the scan line (x) | 19.93 | mm | 0.4 | printed | table 1, image position |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal length needs an index of 1.4848, not the 1.49023 of the table, which is for
  the d line. It is the index of acrylic near 780 nm, so the focal length is meant for the
  infrared laser. With this index the light of the turning mirror comes together 19.93 mm behind
  the lens (printed 19.93).
- The table was read by an AI from the text of the patent and traced before it was taken.
