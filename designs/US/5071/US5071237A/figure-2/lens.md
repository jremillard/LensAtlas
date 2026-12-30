# Camera lens, 13 elements, 10 to 26 mm, f/2.8

- lens: US5071237A/figure-2
- source: US5071237A
- example: Table for FIGS. 2a to 2c in text.md
- type: camera lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 26
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by U.S. Philips Corp. from the patent "Zoom lens for an electronic camera". It has 13
elements with spherical surfaces only. The focal length is 10 to 26 mm at f/2.8. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 3 behind surface 14, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 5.5.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d7 | d12 | d23 |
|---|---|---|---|---|---|
| 1 | 26 | 2.8 | 9.536 | 0.6692 | 12.47368 |
| 2 | 16 | 2.8 | 5.9749 | 4.2229 | 13.21232 |
| 3 | 10 | 2.8 | 1.7391 | 8.4575 | 12.79184 |

## Prescription

| surface | radius | thickness | material | semi-diameter | remarks |
|---|---|---|---|---|---|
| 1 | infinity | 2.5 | 1.7918 | 26.5 | element 1 |
| 2 | 42.7807486631 | 10.5 | 1.6229 | 24 | element 2 |
| 3 | -144.5922498554 | 0.2 | air | 24 |  |
| 4 | 49.4193229553 | 5.6 | 1.6229 | 21.5 | element 3 |
| 5 | 367.3769287289 | 0.2 | air | 21.5 |  |
| 6 | 20.8181534298 | 6.2 | 1.694 | 16.2 | element 4 |
| 7 | 56.8504832291 | d7 | air | 16.2 |  |
| 8 | 385.0596842511 | 1 | 1.694 | 9.5 | element 5 |
| 9 | 6.8255658394 | 5.2 | air | 6.1 |  |
| 10 | -31.4336906296 | 3.5 | 1.7918 | 5.9 | element 6 |
| 11 | -7.564067653 | 1 | 1.6229 | 5.9 | element 7 |
| 12 | 51.2846812657 | d12 | air | 5.9 |  |
| 13 | -39.996800256 | 1.2 | 1.6229 | 4.5 | element 8 |
| 14 | -15.1636920557 | 9.4102 | air | 4.5 |  |
| 15 | -48.7638367387 | 3.5 | 1.7923 | 5.1 | element 9 |
| 16 | -5.8578533311 | 1 | 1.7918 | 5.1 | element 10 |
| 17 | -20.9305732884 | 2.8052 | air | 6 |  |
| 18 | infinity | 1 | 1.5187 | 8 | element 11 |
| 19 | infinity | 3 | air | 8 |  |
| 20 | 154.416306362 | 3 | 1.6229 | 8 | element 12 |
| 21 | -39.603960396 | 1.3156 | air | 8 |  |
| 22 | 22.9922056423 | 3 | 1.6229 | 8 | element 13 |
| 23 | infinity | d23 | air | 8 | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 26 | mm | 0.104 | printed | Table for FIGS. 2a to 2c in text.md |
| f_2 | focal length | position 2 | 16 | mm | 0.064 | printed | Table for FIGS. 2a to 2c in text.md |
| f_3 | focal length | position 3 | 10 | mm | 0.04 | printed | Table for FIGS. 2a to 2c in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the text speaks of an image sensor with a diagonal of 11 mm and a zoom lens with the same
  picture diagonal; half of that is used.
- Stop: the text says that the pupil PP' is for example 3 mm from the lens L_6; in this figure it
  lies behind that lens, in front of L_7. The distance can be varied.
- **Doubtful values:** a ray tracer gives other values than these: `f_1` (calculated 25.808), `f_3`
  (calculated 10.14). The printed focal lengths are rounded or belong to slightly other spaces.
- The index of the second part of lens L_1 is printed as 1.6629 in both tables of the patent. With
  1.6229 (the glass that is printed for most other lenses, and the partner of 1.7918 in lens L_5 of
  the first table) the focal lengths come out as 25.81, 16.01, 10.14 mm instead of 26, 16, 10; with
  1.6629 they are 4 to 10 % too long. 1.6229 is used.
- The patent prints curvatures, not radii; the radius here is 1 divided by the curvature.
- The image moves a little during the zoom. The text says that the focus is set again at every
  position by moving the front group.
- The text prints surface S_14 split over two lines: curvature -0.065947, thickness 9.4102.
- The table was read by an AI from the text of the patent and traced before it was taken.
