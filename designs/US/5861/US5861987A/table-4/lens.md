# Stereo endoscope that splits the light behind the relay lenses, second embodiment

- lens: US5861987A/table-4
- source: US5861987A
- example: Table 4, second embodiment, in text.md
- type: endoscope
- elements: 33
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.13372
- wavelength_um: 0.5876
- reading: AI

## Description

The lenses in the tube of a stereo endoscope for surgery, by Olympus. One wide-angle lens makes a
picture, and relay lenses of long glass rods carry it through the tube. The two pictures for the
left and right eye are parted only behind the tube, by a stop with two holes. This table goes on to
the camera.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 40 from surface 1.
- Stop: surface 6.
- Numerical aperture at the object 0.004.
- Field: object heights up to 25.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.51633 / 64.1 |  |
| 2 | infinity | 0.3 | air |  |
| 3 | infinity | 1.5 | 1.72916 / 54.7 |  |
| 4 | 4.456 | 2.5 | air |  |
| 5 | infinity | 22.02 | 1.883 / 40.8 |  |
| 6 | infinity | 5.39 | 1.883 / 40.8 | stop |
| 7 | -10.399 | 1.02 | air |  |
| 8 | -8.619 | 2 | 1.62004 / 36.3 |  |
| 9 | infinity | 3.5 | 1.788 / 47.4 |  |
| 10 | -14.168 | 2.28 | air |  |
| 11 | 24.181 | 6.14 | 1.51633 / 64.1 |  |
| 12 | -11.747 | 3 | 1.78472 / 25.7 |  |
| 13 | infinity | 8.65 | air |  |
| 14 | 38.289 | 3 | 1.59551 / 39.2 |  |
| 15 | 11.422 | 6 | 1.51633 / 64.1 |  |
| 16 | -19.272 | 10 | air |  |
| 17 | 17.756 | 32.5 | 1.51633 / 64.1 |  |
| 18 | -9.403 | 1.5 | 1.801 / 35.0 |  |
| 19 | -18.636 | 0.5 | air |  |
| 20 | 36.09 | 2 | 1.72916 / 54.7 |  |
| 21 | infinity | 22 | 1.51633 / 64.1 |  |
| 22 | infinity | 2 | 1.72916 / 54.7 |  |
| 23 | -36.09 | 0.5 | air |  |
| 24 | 18.636 | 1.5 | 1.801 / 35.0 |  |
| 25 | 9.403 | 32.5 | 1.51633 / 64.1 |  |
| 26 | -17.756 | 10 | air |  |
| 27 | 17.756 | 32.5 | 1.51633 / 64.1 |  |
| 28 | -9.403 | 1.5 | 1.801 / 35.0 |  |
| 29 | -18.636 | 0.5 | air |  |
| 30 | 36.09 | 2 | 1.72916 / 54.7 |  |
| 31 | infinity | 22 | 1.51633 / 64.1 |  |
| 32 | infinity | 2 | 1.72916 / 54.7 |  |
| 33 | -36.09 | 0.5 | air |  |
| 34 | 18.636 | 1.5 | 1.801 / 35.0 |  |
| 35 | 9.403 | 32.5 | 1.51633 / 64.1 |  |
| 36 | -17.756 | 20.95 | air |  |
| 37 | 51.24 | 4.9 | 1.72916 / 54.7 |  |
| 38 | -30.808 | 0.35 | air |  |
| 39 | 15.166 | 4.93 | 1.617 / 62.8 |  |
| 40 | 47.26 | 1.65 | 1.5927 / 35.3 |  |
| 41 | 10.61 | 7 | air |  |
| 42 | -8.871 | 2.07 | 1.7552 / 27.5 |  |
| 43 | -42.795 | 7.38 | 1.6968 / 56.5 |  |
| 44 | -13.948 | 0.48 | air |  |
| 45 | infinity | 4.7 | 1.804 / 46.6 |  |
| 46 | -45.751 | 8.66 | air |  |
| 47 | infinity | 31.26 | air |  |
| 48 | 47.104 | 3.5 | 1.51633 / 64.1 |  |
| 49 | -22.015 | 1.5 | 1.78472 / 25.7 |  |
| 50 | -48.137 | 1 | air |  |
| 51 | 79.158 | 3 | 1.5725 / 57.8 |  |
| 52 | -79.158 | 32.174 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | image distance from the last surface | object at 40 mm | 32.174 | mm | 0.3 | printed | table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: 40 mm, printed in Table 2, which also counts for this embodiment.
- Surface 11: the table prints no index, as if there were air. With the glass 1.51633, which the
  table uses in many places, the picture lies in the middle between lens and first rod (5.018 mm,
  half of the printed 10), and the light is parallel behind surface 46, as the text says. So this
  glass is used here.
- The camera lens of the patent is there twice, side by side, behind the two holes of the stop. Here
  it is put on the axis.
- Aperture: a choice. The patent gives the numerical aperture inside the relay lenses.
- Stop: not marked in this table. The two pieces of glass meet here, as at the entrance pupil of the
  first embodiment.
- The table was read by an AI from the text of the patent and traced before it was taken.
