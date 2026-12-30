# Camera lens, 13 elements, 10.7 to 25 mm, f/2.8 to 4

- lens: US5071237A/figure-3
- source: US5071237A
- example: Table for FIGS. 3a to 3c in text.md
- type: camera lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.7 to 25
- f_number: 2.8 to 4
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by U.S. Philips Corp. from the patent "Zoom lens for an electronic camera". It has 13
elements with spherical surfaces only. The focal length is 10.7 to 25 mm at f/2.8 to 4. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 13, diameter 4.4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 5.5.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d7 | d12 | d24 |
|---|---|---|---|---|---|
| 1 | 25 | 2.8 | 13.0499 | 3.7591 | 12.66094 |
| 2 | 16 | not given | 8.5994 | 8.1989 | 12.76852 |
| 3 | 10.7 | 4 | 3.8037 | 12.9857 | 12.17392 |

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | 15625 | 2.5 | 1.7918 | 26.4 | element 1 |
| 2 | 59.8766540926 | 8.4 | 1.6229 | 24.5 | element 2 |
| 3 | -184.5018450185 | 0.2 | air | 24.5 |  |
| 4 | 45.9770114943 | 5.9 | 1.6229 | 22 | element 3 |
| 5 | 203.4587995931 | 0.2 | air | 22 |  |
| 6 | 27.7015983822 | 5.1 | 1.694 | 17.5 | element 4 |
| 7 | 68.3200109312 | d7 | air | 17.5 |  |
| 8 | infinity | 1.2 | 1.694 | 9.5 | element 5 |
| 9 | 7.7893146182 | 4.3 | air | 6.35 |  |
| 10 | -22.9510454201 | 3.1 | 1.7918 | 6.3 | element 6 |
| 11 | -8.6771660376 | 1 | 1.6229 | 6.3 | element 7 |
| 12 | -136.761487965 | d12 | air | 6.75 |  |
| 13 | infinity | 3.5 | air | 2.2 | stop |
| 14 | -114.8633126579 | 1.4 | 1.6229 | 4.5 | element 8 |
| 15 | -18.063583815 | 5.7716 | air | 4.5 |  |
| 16 | -140.924464487 | 3.3 | 1.7923 | 5.85 | element 9 |
| 17 | -7.6289870994 | 1 | 1.7918 | 5.85 | element 10 |
| 18 | -32.0061451799 | 4.8592 | air | 7 |  |
| 19 | infinity | 1 | 1.5187 | 8 | element 11 |
| 20 | infinity | 3 | air | 8 |  |
| 21 | 106.0332944545 | 3 | 1.6229 | 8.5 | element 12 |
| 22 | -56.7279328341 | 0.2 | air | 8.5 |  |
| 23 | 25.5036980362 | 3 | 1.6229 | 9 | element 13 |
| 24 | 138.3317194633 | d24 | air | 9 | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25 | mm | 0.1 | printed | Table for FIGS. 3a to 3c in text.md |
| f_2 | focal length | position 2 | 16 | mm | 0.064 | printed | Table for FIGS. 3a to 3c in text.md |
| f_3 | focal length | position 3 | 10.7 | mm | 0.0428 | printed | Table for FIGS. 3a to 3c in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the text speaks of an image sensor with a diagonal of 11 mm and a zoom lens with the same
  picture diagonal; half of that is used.
- **Doubtful values:** a ray tracer gives other values than these: `f_1` (calculated 24.836), `f_3`
  (calculated 10.782). The printed focal lengths are rounded or belong to slightly other spaces.
- The index of the second part of lens L_1 is printed as 1.6629 in both tables of the patent. With
  1.6229 (the glass that is printed for most other lenses, and the partner of 1.7918 in lens L_5 of
  the first table) the focal lengths come out as 24.84, 16.03, 10.78 mm instead of 25, 16, 10.7;
  with 1.6629 they are 4 to 10 % too long. 1.6229 is used.
- The patent prints curvatures, not radii; the radius here is 1 divided by the curvature.
- The image moves a little during the zoom. The text says that the focus is set again at every
  position by moving the front group.
- The row PP' is the pupil and is entered as the stop.
- The table was read by an AI from the text of the patent and traced before it was taken.
