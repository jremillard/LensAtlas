# Infrared zoom telescope with mirrors and germanium lenses, f = 750 to 3010 mm, F/1.5 to F/6

- lens: US5114238A/table-1
- source: US5114238A
- example: Tables I to V, in text.md
- type: infrared telescope
- elements: 8
- surfaces: sphere, mirror
- materials: model glass
- configurations: 4
- object: infinity
- wavelength_um: 10.0
- reading: AI

## Description

A zoom telescope for heat radiation of 8 to 12 µm, by Lockheed. A main mirror of 500 mm and a mirror
lens form an intermediate image, and five germanium lenses, four of which move, pass it on to the
detector. All lenses are of one material.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at 10 µm.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: 500.
- Half field: see the table.
- Image: surface 16, plane.

| position | d4 | d6 | d8 | d10 | d12 | d13 | F-number | half field (deg) |
|---|---|---|---|---|---|---|---|---|
| 1 | 613.819 | 277.11 | 107.703 | 11.203 | 10.004 | 58.081 | 1.5 | 0.5 |
| 2 | 638.988 | 245.098 | 62.225 | 16.599 | 9.969 | 105.037 | 3 | 0.24 |
| 3 | 559.611 | 259.858 | 39.808 | 18.702 | 9.965 | 189.95 | 4.5 | 0.16 |
| 4 | 524.552 | 272.413 | 2.705 | 20.889 | 9.958 | 247.502 | 6 | 0.12 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -1782.818 | -625.945 | mirror | main mirror |
| 2 | sphere | 13177.7 | -20 | 4.003073 | mirror lens, light goes in |
| 3 | sphere | -3439.984 | 20 | mirror | mirrored back of the lens |
| 4 | sphere | 13177.7 | d4 | air | the same front surface, light goes out |
| 5 | sphere | 1614.909 | 20 | 4.003073 | germanium |
| 6 | sphere | -3963.493 | d6 | air |  |
| 7 | sphere | -92.815 | 24 | 4.003073 | germanium |
| 8 | sphere | -98.305 | d8 | air |  |
| 9 | sphere | 105.429 | 24 | 4.003073 | germanium |
| 10 | sphere | 227.389 | d10 | air |  |
| 11 | sphere | 426.239 | 20 | 4.003073 | germanium |
| 12 | sphere | 108.985 | d12 | air |  |
| 13 | sphere | infinity | d13 | air | Lyot stop |
| 14 | sphere | 49.464 | 20 | 4.003073 | germanium |
| 15 | sphere | 65.014 | 14.076 | air |  |
| 16 | sphere | infinity |  |  | image |

Materials are the index of germanium at 10 µm.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 750 | mm | 3 | printed | text: designed for 750 mm |
| f_2 | focal length | position 2 | 1501.9 | mm | 6.01 | printed | text |
| f_3 | focal length | position 3 | 2243.7 | mm | 8.97 | printed | text |
| f_4 | focal length | position 4 | 3009.7 | mm | 12 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no index. The one here, 4.003073, is what another Lockheed patent on infrared
  lenses, US5446581A, prints for germanium at 10 µm. With it all four printed focal lengths follow
  to 0.05 %.
- The focal length comes out negative because there is an intermediate image.
- The back distance is held at 14.076 mm while the lenses move. The paraxial image is up to 1 mm
  away from it, but the best focus of all rays on the axis is calculated at 14.12, 13.75, 13.99 and
  14.20 mm.
- The patent gives the full field; half of it is used here.
- The table was read by an AI from the text of the patent and traced before it was taken.
