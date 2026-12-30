# Oil immersion objective for polarizing microscopes, NA 1.3

- lens: US6137626A/table-8
- source: US6137626A
- example: Table 8, in text.md
- type: microscope objective
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- numerical_aperture: 1.3
- wavelength_um: 0.5876
- reading: AI

## Description

An oil immersion objective by Olympus for polarizing microscopes, with a high aperture of 1.3. Many
of its lenses are fluorite or similar glass. The table even lists the thin layers of cement between
the lenses.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Light comes from the side of the image and is focused on the specimen, as usual for microscope
  objectives. The patent lists the surfaces from the specimen, so the order is turned round here and
  all radii have the other sign. The remarks have the surface numbers of the patent.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 11.71.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.06 | 1.56 | 1.50378 / 66.8 | patent surface 23 |
| 2 | 14.52 | 0.01 | 1.56444 / 43.8 | patent surface 22 |
| 3 | 14.52 | 4.82 | 1.58144 / 40.8 | Cement, patent surface 21 |
| 4 | -18.69 | 11.2 | air | patent surface 20 |
| 5 | 17.07 | 1.6 | 1.67790 / 55.3 | patent surface 19 |
| 6 | 7.78 | 0.01 | 1.56444 / 43.8 | patent surface 18 |
| 7 | 7.78 | 6.06 | 1.43389 / 95.2 | Cement, patent surface 17 |
| 8 | -15.82 | 0.01 | 1.56444 / 43.8 | patent surface 16 |
| 9 | -15.82 | 1.49 | 1.59551 / 39.2 | Cement, patent surface 15 |
| 10 | 111.95 | 0.84 | air | patent surface 14 |
| 11 | 9.4 | 6.7 | 1.49700 / 81.1 | patent surface 13 |
| 12 | -9.39 | 0.01 | 1.56444 / 43.8 | patent surface 12 |
| 13 | -9.39 | 1.09 | 1.58144 / 40.8 | Cement, patent surface 11 |
| 14 | 7.84 | 0.01 | 1.56444 / 43.8 | patent surface 10 |
| 15 | 7.84 | 4.1 | 1.43875 / 95.0 | Cement, patent surface 9 |
| 16 | -118.41 | 0.27 | air | patent surface 8 |
| 17 | 5.32 | 3.01 | 1.49700 / 81.1 | patent surface 7 |
| 18 | 32.9 | 0.1 | air | patent surface 6 |
| 19 | 2.38 | 2.78 | 1.78650 / 50.0 | patent surface 5 |
| 20 | 1.44 | 0.01 | 1.56444 / 43.8 | patent surface 4 |
| 21 | 1.44 | 0.3 | 1.50378 / 66.8 | Cement, patent surface 3 |
| 22 | infinity | 0.13 | 1.515 / 43 | patent surface 2 |
| 23 | infinity | 0.17 | 1.52100 / 56.0 | Oil, patent surface 1 |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | image distance, the thickness of the cover glass | parallel light | 0.17 | mm | 0.012 | printed | table 8, surface 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- No focal length is printed. The table gives 4.505 mm, and parallel light meets on the specimen
  side of the cover glass within 0.007 mm. That proves the table. With a tube lens of 180 mm the
  magnification is 40.
- The last distance is the cover glass, 0.17 mm thick; the specimen lies on its far face (patent
  surface 1).
- Patent surface 19: the Abbe number is printed as 5.53; Table 11 of the same patent has 55.3 for
  the same lens.
- Aperture: twice the focal length times the printed numerical aperture of 1.3.
- Table 11 is this objective behind the condenser of Table 1, without the cement; it is not listed
  on its own.
- The patent also gives the coatings of the faces and the phase differences they make.
- The table was read by an AI from the text of the patent and traced before it was taken.
