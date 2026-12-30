# Close-up attachment with its main lens, 0.454 to 1.085 times

- lens: US6002533A/embodiment-2
- source: US6002533A
- example: Table 2 with the main lens of Table 1 in text.md
- type: close-up lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 79.273 to 80.552
- magnification: -0.454 to -1.085
- wavelength_um: 0.5876
- reading: AI

## Description

A close-up attachment by Asahi Kogaku Kogyo Kabushiki Kaisha: three single lenses (surfaces 1 to 6)
screwed in front of a 100 mm main lens (surfaces 7 to 17) for a single-lens reflex camera. With the
main lens set to infinity it takes pictures 0.454 times life size, with the main lens at its
shortest distance 1.085 times. The patent wants to replace expensive macro lenses.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Aperture: 18.9 mm diameter at the stop.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | magnification | object distance | d11 | d17 |
|---|---|---|---|---|---|
| 1 | 79.273 | -0.454 | 213.733 | 9.3 | 77.41758 |
| 2 | 80.552 | -1.085 | 112.308 | 11.58 | 127.2768 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.91 | 6.95 | 1.7725 / 49.6 | element 1 |
| 2 | -500 | 3.1 | air |  |
| 3 | -67.434 | 2.7 | 1.64769 / 33.8 | element 2 |
| 4 | 141.696 | 3.71 | air |  |
| 5 | -77.134 | 4.41 | 1.834 / 37.2 | element 3 |
| 6 | -48.983 | 1 | air |  |
| 7 | 46.5 | 4.4 | 1.72 / 43.7 | element 4 |
| 8 | 95.9 | 0.2 | air |  |
| 9 | 25.064 | 4.8 | 1.6779 / 55.3 | element 5 |
| 10 | 48.8 | 2.8 | 1.62004 / 36.3 | element 6 |
| 11 | 17.75 | d11 | air |  |
| 12 | infinity | 4 | air | stop |
| 13 | -83.484 | 2.5 | 1.744 / 44.8 | element 7 |
| 14 | -43.469 | 3.45 | air |  |
| 15 | -28.598 | 9 | 1.74077 / 27.8 | element 8 |
| 16 | -168.97 | 10 | 1.72 / 43.7 | element 9 |
| 17 | -33.124 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_attachment | focal length of the attachment | surfaces 1 to 6 | 220.151 | mm | 0.11 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the magnifications, not the distance of the object. The object distances here
  are those that give the printed magnifications. With the main lens at infinity, the picture then
  lies in all three embodiments at the focus of the main lens alone.
- The printed F-numbers are 4 at infinity and 6 at the shortest distance. A stop of 18.9 mm gives
  both: it lets a beam of 25 mm into the 100 mm main lens.
- The stop is printed as 4.00 mm in front of the surface that is number 13 here (12 in the patent).
- The patent prints the main lens in Table 1 only and says that this embodiment uses the same one.
- The table was read by an AI from the text of the patent and traced before it was taken.
