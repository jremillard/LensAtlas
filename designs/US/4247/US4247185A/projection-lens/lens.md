# Projection lens of a pocket microfilm reader, 100X, 1.07 mm

- lens: US4247185A/projection-lens
- source: US4247185A
- example: Table "100X Retrofocus Lens", in text.md
- type: projection lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

The tiny projection lens of a pocket reader for microfilm. It shows a picture of 0.7 mm enlarged 100
times on a screen that is only about 14 cm away. It is a retrofocus lens: large weak lenses in
front, small strong ones near the film. Three of the lenses are plastic.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 93.6982 from surface 1.
- Stop: surface 10.
- Aperture: 2.3785 mm diameter at the stop.
- Field: image heights up to 0.357.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.6916 | 2.9858 | 1.591308 | element 33, polystyrene |
| 2 | -38.5956 | 7.7483 | air |  |
| 3 | 12.8025 | 1.5 | 1.492578 | element 32, acrylic |
| 4 | 3.8235 | 0.9261 | air |  |
| 5 | 138.8686 | 1.5 | 1.492578 | element 31, acrylic |
| 6 | 4.3266 | 27.1417 | air |  |
| 7 | 12.1934 | 2.0841 | 1.48749/70.41 | element 25, FK5 |
| 8 | -6.0455 | 1.5 | 1.717/48.0 | element 24, LAFN3 |
| 9 | -11.329 | 1.0748 | air |  |
| 10 | infinity | 0.5 | air | stop |
| 11 | 6.9698 | 1.5 | 1.48749/70.41 | element 23, FK5 |
| 12 | -5.9815 | 1.5 | 1.78472/25.68 | element 22, SF11 |
| 13 | -38.7259 | 0.5 | air |  |
| 14 | 4.3593 | 3.8411 | 1.7335/51.7 | element 21, LAKN16 |
| 15 | infinity | 1.5004 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image behind the last surface |  | 1.5004 | mm | 0.006 | printed | table, text.md: 1.5004 |
| total_f | focal length |  | 1.2 | mm | 0.14 | printed | text.md: short overall focal length (1.2 mm) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Left out: the field lens 41 in front, 10.5 mm of acrylic with an aspheric back. The text prints
  only the heading of its aspheric constants, not the numbers. The object here is the picture at the
  back of the field lens.
- The plastic index is printed as 492.578 and 591.308 with the remark that 1 is taken off. The index
  of the glasses is from the catalog, by the printed names.
- The spaces between the lenses stand at the end of the row of the element in the table. The text
  calls the space behind element 41 once 83.6982, but the table has 93.6982. With 93.6982 the image
  falls on the film exactly.
- The table was read by an AI from the text of the patent and traced before it was taken.
