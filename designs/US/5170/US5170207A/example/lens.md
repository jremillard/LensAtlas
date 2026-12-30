# Stepper lens 1/5x, NA 0.48, for 248 nm, all silica with a Fresnel lens for the color

- lens: US5170207A/example
- source: US5170207A
- example: numerical data, in text.md
- type: lithography, lenses
- elements: 24
- surfaces: sphere
- materials: fused silica
- configurations: 1
- object: finite
- magnification: -0.2
- numerical_aperture: 0.48
- wavelength_um: 0.24838
- reading: AI

## Description

A lens that projects the pattern of a mask onto a silicon wafer, five times smaller, by Olympus. It
works with the deep ultraviolet light of a krypton fluoride laser (248 nm). All 23 lenses are of the
same material, fused silica, so they cannot correct the color error of the laser line by themselves.
A thin diffractive Fresnel lens near the pupil does that. The table runs from the mask to the wafer.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the wavelength of the laser (248.38 nm).

## System

- Object at a distance of 120 from surface 1.
- Stop: not given in the text. Use surface 25. No expected value depends on it.
- Numerical aperture at the object 0.096.
- Field: image heights up to 12.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 702.715 | 13.388428 | 1.50838 |  |
| 2 | -412.05344 | 0.1 | air |  |
| 3 | 287.93567 | 10 | 1.50838 |  |
| 4 | 121.2741 | 9.174659 | air |  |
| 5 | 383.42582 | 10 | 1.50838 |  |
| 6 | 146.23108 | 27.269701 | air |  |
| 7 | 287.4464 | 16.320602 | 1.50838 |  |
| 8 | -413.99164 | 0.1 | air |  |
| 9 | 220.91743 | 15.779223 | 1.50838 |  |
| 10 | -924.03021 | 0.1 | air |  |
| 11 | 169.88925 | 31.676503 | 1.50838 |  |
| 12 | -268.54719 | 0.1 | air |  |
| 13 | -8604.06718 | 10 | 1.50838 |  |
| 14 | 65.40354 | 18.43789 | air |  |
| 15 | -146.49874 | 10 | 1.50838 |  |
| 16 | 92.1198 | 0.845321 | air |  |
| 17 | 96.26337 | 10 | 1.50838 |  |
| 18 | 143.7054 | 61.243443 | air |  |
| 19 | 247.95518 | 16.399016 | 1.50838 |  |
| 20 | -288.09993 | 0.1 | air |  |
| 21 | 3429.89125 | 9.996194 | 1.50838 |  |
| 22 | -471.14586 | 71.258955 | air |  |
| 23 | -1631.6253 | 10 | 1.50838 |  |
| 24 | 140.1234 | 20.088173 | air |  |
| 25 | -90.29431 | 36.141002 | 1.50838 |  |
| 26 | -1014.0096 | 10.514704 | air |  |
| 27 | -252.97273 | 17.56028 | 1.50838 |  |
| 28 | -142.68857 | 0.1 | air |  |
| 29 | 1597.79878 | 27.236473 | 1.50838 |  |
| 30 | -168.48984 | 0.1 | air |  |
| 31 | 319.38449 | 20.481812 | 1.50838 |  |
| 32 | -1178.90075 | 0.1 | air |  |
| 33 | 5650000 | 0 | 10001 | Fresnel lens (diffractive), as a very thin lens of a huge index |
| 34 | infinity | 0.1 | air |  |
| 35 | 150.50571 | 23.320296 | 1.50838 |  |
| 36 | 508.80969 | 0.1 | air |  |
| 37 | 112.91401 | 50 | 1.50838 |  |
| 38 | 90.23504 | 15.038476 | air |  |
| 39 | 594.95644 | 10 | 1.50838 |  |
| 40 | 181.42134 | 0.1 | air |  |
| 41 | 109.7464 | 21.879753 | 1.50838 |  |
| 42 | 68.31087 | 3.950723 | air |  |
| 43 | 101.99838 | 35.171066 | 1.50838 |  |
| 44 | 67.7517 | 0.1 | air |  |
| 45 | 52.2553 | 14.318985 | 1.50838 |  |
| 46 | -200.48137 | 1.308322 | air |  |
| 47 | -132.18925 | 8 | 1.50838 |  |
| 48 | -295.06153 | 12.00012 | air |  |

Materials are given by their index: 1.50838 is synthetic fused silica.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -0.2 |  | 0.0008 | printed | numerical data in text.md |
| bf | paraxial image from the last surface of the table |  | 12 | mm | 0.048 | printed | numerical data in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not say where it is. Lenses of this kind have parallel middle rays on the
  image side. With the stop at surface 25 they reach the image nearly straight, so that is the best
  guess.
- Two radii have lost their minus sign in the text: r_20 (288.09993) and r_25 (90.29431). With both
  signs changed, the image lies 12.0001 mm behind the last surface with a magnification of
  -0.200003, as printed (12.0 and 1/5). No other pair of signs does that, and the light on the axis
  then meets within a small part of a wave.
- The index of the Fresnel lens is printed as "n=1.0001", but the text calls it "ultrahigh-index".
  It is 10001: only then the image and the magnification fit. Surfaces 33 and 34 are this lens, with
  a thickness of zero.
- Aperture: the patent gives the numerical aperture at the image, 0.48. At the object it is smaller
  by the magnification.
- The printed exposure area has a diameter of 24 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
