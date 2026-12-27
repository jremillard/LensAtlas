# Miniature camera lens, 5 elements, 3.76 mm, f/2.06

- lens: US9482844B2/embodiment-8
- source: US9482844B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.76
- f_number: 2.06
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing device and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 3.76 mm at f/2.06, with a half field of 37.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.331 | air | stop |
| 2 | 1.407 | 0.628 | 1.544 / 55.9 | element 1, asphere |
| 3 | 15.524 | 0.03 | air | asphere |
| 4 | 9.476 | 0.25 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.485 | 0.348 | air | asphere |
| 6 | 31.625 | 0.271 | 1.639 / 23.5 | element 3, asphere |
| 7 | 22.414 | 0.336 | air | asphere |
| 8 | -4.583 | 0.665 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.283 | 0.569 | air | asphere |
| 10 | -16.944 | 0.32 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.516 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.293 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.4032 | 1.9387E-01 | -9.0238E-02 | 1.4748E-01 | -3.4181E-01 | 4.9152E-01 | -2.7385E-01 | 0 |
| 3 | 75.885 | -2.9502E-01 | 1.0398E+00 | -1.6442E+00 | 1.4755E+00 | -1.1186E+00 | 4.4258E-01 | 0 |
| 4 | -98.296 | -3.4785E-01 | 1.4252E+00 | -2.6847E+00 | 3.3354E+00 | -2.9759E+00 | 1.2254E+00 | 0 |
| 5 | -11.444 | -2.5264E-02 | 5.3536E-01 | -1.1695E+00 | 2.1151E+00 | -2.2473E+00 | 1.0628E+00 | 0 |
| 6 | -99 | -2.5949E-01 | 1.2741E-01 | -2.6171E-01 | 4.414E-01 | -1.1403E-01 | -7.5197E-02 | 0 |
| 7 | -1.5808 | -1.791E-01 | 5.9272E-02 | -7.2068E-02 | 1.2619E-01 | -8.6438E-03 | -2.6605E-02 | 0 |
| 8 | 6.7652 | 1.5558E-02 | -2.1364E-02 | 1.7043E-02 | 2.8632E-02 | -2.485E-02 | 5.0874E-03 | 0 |
| 9 | -6.1337 | -2.081E-01 | 2.7888E-01 | -2.8434E-01 | 2.1839E-01 | -9.5188E-02 | 2.0697E-02 | -1.7676E-03 |
| 10 | -15.001 | -2.4038E-01 | 1.7337E-01 | -8.6837E-02 | 3.0134E-02 | -6.2797E-03 | 6.9661E-04 | -3.1629E-05 |
| 11 | -9.1931 | -1.2417E-01 | 6.8169E-02 | -2.7917E-02 | 7.2696E-03 | -1.168E-03 | 1.044E-04 | -3.8824E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.76 | mm | 0.015 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.8 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.35 | mm | 0.0428 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -121.83 | mm | 0.975 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.06 | mm | 0.0245 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.54 | mm | 0.0203 | printed | TABLE-US-00021 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 1.38 | mm | 0.006 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 0.990151). The patent means something else, or the number was misread.
