# Eyepiece of an endoscope with a focusing lens and the lens of a TV camera, magnification 1.92

- lens: US6069651A/embodiment-4
- source: US6069651A
- example: Embodiment 4, in text.md
- type: relay lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1.92
- wavelength_um: 0.5876
- reading: AI

## Description

The back end of a rigid endoscope with a television camera on it, by Olympus. The eyepiece, a
focusing adapter with one sapphire lens and the camera head can be taken apart, and cover glasses of
sapphire protect them against steam. The last relay image of the endoscope is thrown onto the
sensor. From the patent "Imaging apparatus for endoscopes".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 4.99 from surface 1.
- Stop: surface 10.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 1 mm
  for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.3873 | 0.2709 | 1.78472 / 25.71 |  |
| 2 | 2.4609 | 0.7827 | 1.66672 / 48.32 |  |
| 3 | -5.6582 | 1.0205 | air |  |
| 4 | infinity | 0.9031 | 1.76820 / 71.79 | cover glass of the endoscope |
| 5 | infinity | 0.9633 | air |  |
| 6 | 5.7565 | 0.4515 | 1.76820 / 71.79 | focusing lens, sapphire |
| 7 | 31.4927 | 0.6044 | air |  |
| 8 | infinity | 1.5052 | 1.76820 / 71.79 | cover glass of the camera |
| 9 | infinity | 0.1505 | air |  |
| 10 | infinity | 0.5208 | air | stop, automatic iris |
| 11 | 1.5457 | 0.5713 | 1.56873 / 63.16 |  |
| 12 | 2.3295 | 0.7455 | air |  |
| 13 | -3.1395 | 0.5986 | 1.80518 / 25.43 |  |
| 14 | 1.6625 | 0.8894 | air |  |
| 15 | 6.0283 | 0.587 | 1.80100 / 34.97 |  |
| 16 | -3.5327 | 4.366405 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_adapter | focal length of the focusing lens and the camera lens together |  | 10.256 | mm | 0.041 | printed | head of the embodiment |
| f_focusing | focal length of the focusing lens |  | 9.1 | mm | 0.03 | printed | head of the embodiment |
| f_camera | focal length of the camera lens |  | 56.882 | mm | 0.228 | printed | head of the embodiment |
| magnification | magnification |  | -1.92 |  | 0.008 | printed | head of the embodiment |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are scaled so that the focusing lens and the camera lens of the third embodiment
  together have a focal length of 10. The scale to real mm is not printed.
- The printed focal length f = 10.256 belongs to the focusing lens with the camera lens, without the
  eyepiece. From the table it is 10.255.
- The object is the last relay image inside the endoscope.
- The image distance is not printed. It is calculated from the printed object distance. The
  magnification then agrees with the printed one.
- The table was read by an AI from the text of the patent and traced before it was taken.
