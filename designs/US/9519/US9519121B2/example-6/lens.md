# Wide-angle lens, 5 elements, 0.985 mm, f/2.38

- lens: US9519121B2/example-6
- source: US9519121B2
- example: Example 6, TABLE-US-00016 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.985
- f_number: 2.38
- half_field_deg: 101.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 5 elements and 8 aspheric surfaces. The focal length is 0.985 mm at f/2.38, with a half field of
101.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 101.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.87884 | 1.00001 | 1.7725 / 49.6 | element 1 |
| 2 | 2.6 | 2.23677 | air |  |
| 3 | 315.43226 | 0.59999 | 1.53391 / 55.89 | element 2, asphere |
| 4 | 0.95921 | 0.3723 | air | asphere |
| 5 | 1.04714 | 1.51365 | 1.61399 / 25.53 | element 3, asphere |
| 6 | 18.60974 | 0.05444 | air | asphere |
| 7 | infinity | 0.21089 | air | stop |
| 8 | -4.72552 | 1.22263 | 1.53391 / 55.89 | element 4, asphere |
| 9 | -0.82256 | 0.15 | air | asphere |
| 10 | 1.48972 | 0.3 | 1.61399 / 25.53 | element 5, asphere |
| 11 | 1.10909 | 0.89999 | air | asphere |
| 12 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.02167 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 7.8601757E-02 | -1.0438912E-01 | 3.3954475E-02 | 3.9656623E-03 | -2.9172087E-03 | 8.1184373E-04 | -3.2808669E-05 |
| 4 | -1 | 3.58538E-01 | -9.6190976E-01 | 5.7133083E-01 | 1.9901858E-01 | -8.0205047E-02 | -3.1528164E-01 | -6.3500984E-02 |
| 5 | -1 | 2.0352713E-01 | -6.0774434E-01 | 5.0958253E-01 | 3.2994291E-01 | -4.8627018E-01 | -1.0784859E-01 | 1.651195E-01 |
| 6 | -1 | -1.4961553E-01 | 1.7430985E+00 | -4.5492949E+00 | -3.7873628E-02 | 1.5478203E+01 | 1.5380024E-01 | -1.7397884E+01 |
| 8 | -1 | -3.4174446E-02 | 6.4992354E-01 | -5.5778449E+00 | 2.2172255E+01 | -5.469634E+01 | 1.1098846E+02 | -3.0969944E+02 |
| 9 | -1 | 1.0265508E-01 | -7.5174448E-01 | 2.3711543E+00 | -3.5250701E+00 | 1.5386927E+00 | 7.5202293E-01 | 1.2113704E+00 |
| 10 | -1 | 0 | -6.5803968E-02 | 0 | -1.6283917E-04 | 0 | -2.6598971E-03 | 0 |
| 11 | -1 | 0 | -1.2355029E-01 | 0 | 1.6162797E-02 | 0 | -4.7442096E-03 | 0 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -2.8167129E-04 | -7.3611556E-05 | -1.1182689E-05 | 1.2214716E-05 | 1.4634191E-05 | 5.457424E-06 | 1.9812807E-07 |
| 4 | 2.9897641E-01 | 1.569293E-02 | 9.1195843E-02 | -9.9619856E-02 | -7.1644512E-02 | -5.8474205E-02 | 6.0468447E-02 |
| 5 | -1.9213306E-03 | 1.4839501E-01 | 1.3897231E-01 | -1.3953609E-01 | 4.1297858E-02 | -8.1488222E-02 | -4.7496419E-02 |
| 6 | -5.144591E+00 | -5.0659318E+01 | -2.0748017E+01 | 6.7950365E+01 | 1.291632E+02 | -1.0878186E+01 | -4.9256198E+01 |
| 8 | 7.2517443E+02 | 3.8349451E+02 | -6.1555149E+03 | 1.097851E+04 | -5.1710392E+03 | 7.0001883E+03 | -2.7093554E+04 |
| 9 | -1.6629199E+00 | -4.6567963E+00 | 6.7934245E+00 | -1.5437339E+00 | 2.6554662E-02 | -8.3545004E-01 | -3.4415976E-01 |
| 10 | 5.606799E-05 | 0 | 0 | 0 | 0 | 0 | 0 |
| 11 | 9.3844398E-05 | 0 | 0 | 0 | 0 | 0 | 0 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | -6.7673931E-07 | -7.5589315E-07 | -1.6608055E-07 | 1.3831044E-07 |
| 4 | 4.9893821E-02 | -7.4884176E-02 | 5.6637811E-02 | -1.7863261E-02 |
| 5 | -5.7174458E-02 | -2.0402556E-01 | 5.2166884E-01 | -2.33024E-01 |
| 6 | 3.7731476E+02 | 1.0944754E+03 | -3.6366675E+03 | 2.0752102E+03 |
| 8 | 8.1732886E+03 | 5.7401634E+04 | -7.1273006E+04 | 2.5293579E+04 |
| 9 | -2.2896657E-01 | 7.891049E-01 | 9.6582602E-02 | -2.2177986E-01 |
| 10 | 0 | 0 | 0 | 0 |
| 11 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.985 | mm | 0.006 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
