# Display relay with beam splitter, 6 elements, 51.53 mm

- lens: US12546988B2/example-1
- source: US12546988B2
- example: Example 1, main optical path, in text.md
- type: display relay with beam splitter
- elements: 6
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 51.53
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A display relay with beam splitter by Shenzhen Nade Optical from the patent "Optical eyepiece system
capable of superimposing optical paths and head-mounted display device". It has 6 elements and two
conic surfaces. The focal length is 51.53 mm. It overlays the picture of a small display on the view
through a microscope or telescope: the light of the display is reflected by a beam splitter into the
tube lens that the view passes too.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 148.0337 from surface 1.
- Stop: surface 5.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Field: object heights up to 11.8.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -31 | 2.918646 | 1.54739 / 53.6312 | element 1 |
| 2 | 75.76519 | 5.070955 | 1.4559 / 90.288 | element 2 |
| 3 | -44.78 | 1.22 | air |  |
| 4 | infinity | 3.52 | 1.51823 / 58.9021 | element 3 |
| 5 | -44 | 25 | air | stop |
| 6 | infinity | 25 | air | folding mirror (beam splitter), drawn straight |
| 7 | 23.80855 | 14.63066 | 1.52501 / 70.361 | element 4, asphere |
| 8 | -162.9895 | 4.287965 | air | asphere |
| 9 | 86.85466 | 12.09253 | 1.7552 / 27.5462 | element 5 |
| 10 | 14.52471 | 10.16369 | air |  |
| 11 | 22.87601 | 10.12802 | 1.69363 / 49.233 | element 6 |
| 12 | 88.22126 | 0.637177 | air |  |
| 13 | infinity | 18.16126 | air |  |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 7 | -0.32785 |
| 8 | -47.05851 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.53 | mm | 0.06 | printed | Table 1 in text.md |
| bf | paraxial image distance from the last surface of the table | object at 148.034 mm | 18.16126 | mm | 0.6 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table starts at the image surface and goes through the tube lens and the beam splitter to the
  display. The file keeps this direction, so the light runs backwards: the object is the image
  surface of the patent, and the image is the display.
- The beam splitter turns the light. Behind it the patent prints radii and thicknesses with the
  opposite sign, as for a mirror. The file is drawn straight: the signs behind surface 6 are
  reversed, and the tilt is not in the table.
- The focal lengths of the two parts are printed too: 180 mm for the tube lens (surfaces 1 to 5) and
  62.2 mm for the display lens (surfaces 7 to 12). This table gives 180.11 and 62.20.
- Surface 5 has the radius -44 in the row "Diaphragm".
- Examples 2 to 4 are not in LensAtlas: with the printed tables their picture is not sharp and lies
  2 to 4 mm behind the display.
- The patent prints an image height H of 23.1 mm at the image surface and 8 mm at the display, and
  23.69 mm and 8.02 mm as the diameters of the two. They are read as full sizes, so the object
  heights go up to 11.8 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
