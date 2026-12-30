# Zoom lens, 19 elements, 1200.006 to 1700 mm, f/5.8 to 8.3

- lens: US5442486A/embodiment-4
- source: US5442486A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1200.006 to 1700
- f_number: 5.8 to 8.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Super-telephoto zoom lens". It has 19 elements
with spherical surfaces only. The focal length is 1200.006 to 1700 mm at f/5.8 to 8.3. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 17. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d8 | d14 | d17 | d24 | d32 | d35 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1200.0061 | 5.8 | 212.2808 | 31.5512 | 233.9327 | 48.6876 | 100.6661 | 43.2984 |
| 2 | 1450.0005 | not given | 212.2808 | 31.5512 | 245.4642 | 24.1954 | 113.6268 | 43.2983 |
| 3 | 1699.9996 | 8.3 | 212.2808 | 31.5512 | 253.9102 | 3.3353 | 126.0409 | 43.2983 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 815.742 | 13.3 | 1.5168 / 64.1 | element 1 |
| 2 | -1530.671 | 4.8 | air |  |
| 3 | 454.79 | 21.8 | 1.49782 / 82.6 | element 2 |
| 4 | -797.345 | 13.57 | air |  |
| 5 | -688.538 | 7 | 1.7495 / 35.2 | element 3 |
| 6 | 928.58 | 0.3 | air |  |
| 7 | 352.84 | 17.3 | 1.49782 / 82.6 | element 4 |
| 8 | -19782 | d8 | air |  |
| 9 | -1091.334 | 6.6 | 1.80458 / 25.5 | element 5 |
| 10 | -326.047 | 5.6 | 1.6968 / 55.6 | element 6 |
| 11 | 202.657 | 11.15 | air |  |
| 12 | -396.087 | 9.2 | 1.80458 / 25.5 | element 7 |
| 13 | -140.999 | 4.1 | 1.79631 / 40.9 | element 8 |
| 14 | -2386.808 | d14 | air |  |
| 15 | 26135.118 | 6.4 | 1.7495 / 35.2 | element 9 |
| 16 | 489.367 | 10.3 | 1.49782 / 82.6 | element 10 |
| 17 | -194.419 | d17 | air |  |
| 18 | 201.277 | 7.3 | 1.74 / 28.2 | element 11 |
| 19 | -118.083 | 2.9 | 1.74443 / 49.5 | element 12 |
| 20 | 119.989 | 6.3 | air |  |
| 21 | -163.06 | 3.7 | 1.78797 / 47.5 | element 13 |
| 22 | 581.004 | 0.1 | air |  |
| 23 | 66.427 | 4 | 1.6516 / 58.5 | element 14 |
| 24 | 65.914 | d24 | air |  |
| 25 | 94.244 | 7.6 | 1.6228 / 57 | element 15 |
| 26 | -249.595 | 3.4 | 1.80454 / 39.6 | element 16 |
| 27 | 102.973 | 3.3 | air |  |
| 28 | 964.783 | 6.9 | 1.48749 / 70.4 | element 17 |
| 29 | -156.566 | 0.1 | air |  |
| 30 | 126.183 | 4.8 | 1.48749 / 70.4 | element 18 |
| 31 | -389.436 | 50 | air |  |
| 32 | infinity | d32 | air |  |
| 33 | infinity | 2 | 1.5168 / 64.1 | element 19 |
| 34 | infinity | 90 | air |  |
| 35 | infinity | d35 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1200.0061 | mm | 4.8 | printed | Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 43.2984 | mm | 7.2000366 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 1450.0005 | mm | 5.8 | printed | Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 43.2983 | mm | 8.700003 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 1699.9996 | mm | 6.8 | printed | Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 43.2983 | mm | 10.1999976 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts the aperture stop S behind the cemented lens at the end of the first lens unit
  (surface 17) and in front of the second lens unit. The distance is not printed.
- **The radius of surface 8 is calculated, not printed.** The table prints 0.000, which stands for a
  plane. With a plane the focal lengths are 1186, 1492 and 1841 and the image does not stay in
  place. With -19782 all three focal lengths and back focal lengths follow to 0.01 mm, as does the
  printed focal length f_10 = 1201.
- Near setting, printed too: for an object at 9005.77 in front of surface 1 the spaces are d8 =
  235.9241 and d14 = 7.9079, the others stay; the magnifications are -0.1401, -0.1693 and -0.1985
  and the image stays in place. The table gives exactly that.
- The table was read by an AI from the text of the patent and traced before it was taken.
